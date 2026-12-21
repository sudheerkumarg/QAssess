from django.db import migrations, models


class Migration(migrations.Migration):
    dependencies = [("assessments", "0016_candidate_is_archived")]

    operations = [
        migrations.AlterField(
            model_name="exam", name="state",
            field=models.CharField(
                choices=[("draft", "Draft"), ("published", "Published"), ("unpublished", "Unpublished"),
                         ("archived", "Archived")],
                default="draft", max_length=12,
            ),
        ),
    ]
