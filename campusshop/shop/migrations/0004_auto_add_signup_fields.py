from django.db import migrations, models

class Migration(migrations.Migration):
    dependencies = [
        ("shop", "0003_order_user"),
    ]

    operations = [
        migrations.AddField(
            model_name="userprofile",
            name="gender",
            field=models.CharField(max_length=10, blank=True, null=True),
        ),
        migrations.AddField(
            model_name="userprofile",
            name="address",
            field=models.TextField(blank=True, null=True),
        ),
        migrations.AddField(
            model_name="userprofile",
            name="campus_building",
            field=models.CharField(max_length=100, blank=True, null=True),
        ),
        migrations.AddField(
            model_name="userprofile",
            name="campus_department",
            field=models.CharField(max_length=100, blank=True, null=True),
        ),
        migrations.AddField(
            model_name="userprofile",
            name="tel_number",
            field=models.CharField(max_length=20, blank=True, null=True),
        ),
        migrations.AddField(
            model_name="userprofile",
            name="user_title",
            field=models.CharField(max_length=20, blank=True, null=True),
        ),
    ]
