from time import monotonic, sleep

from django.core.management.base import BaseCommand, CommandError
from django.db import close_old_connections

from assessments.descriptive_grading import ProviderFailure, configured_provider
from assessments.descriptive_jobs import process_one


READINESS_INTERVAL = 60
READINESS_RETRY_INTERVAL = 15
POLL_INTERVAL = 5


class Command(BaseCommand):
    help = "Process descriptive grading proposals using the configured provider."

    def add_arguments(self, parser):
        mode = parser.add_mutually_exclusive_group()
        mode.add_argument("--watch", action="store_true")
        mode.add_argument("--once", action="store_true", help="Process up to one eligible job and exit (default).")
        mode.add_argument("--check", action="store_true", help="Check local model readiness without grading.")

    def handle(self, *args, **options):
        provider = configured_provider()
        if provider is None:
            raise CommandError("Descriptive grading provider configuration is missing or invalid.")
        if options["check"]:
            try:
                provider.readiness()
            except ProviderFailure as failure:
                raise CommandError(f"Local grading is unavailable ({failure}).") from None
            self.stdout.write("Local model is installed and reachable.")
            return
        self.stdout.write(f"Descriptive grading worker started. Model={provider.model}. Poll interval={POLL_INTERVAL}s.")
        next_idle_log = 0

        def report(event, message):
            nonlocal next_idle_log
            if event == "idle":
                now = monotonic()
                if now < next_idle_log:
                    return
                next_idle_log = now + READINESS_INTERVAL
            self.stdout.write(message)

        next_check = 0
        while True:
            if monotonic() >= next_check:
                try:
                    provider.readiness()
                except ProviderFailure as failure:
                    message = f"Local grading is unavailable ({failure})."
                    if not options["watch"]:
                        raise CommandError(message) from None
                    self.stderr.write(message)
                    sleep(READINESS_RETRY_INTERVAL)
                    continue
                next_check = monotonic() + READINESS_INTERVAL
                self.stdout.write("Local model ready. Polling PostgreSQL for descriptive grading jobs.")

            close_old_connections()
            if process_one(provider, report=report) is not None:
                next_check = 0
            if not options["watch"]:
                return
            sleep(POLL_INTERVAL)
