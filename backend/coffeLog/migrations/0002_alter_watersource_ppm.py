from django.db import migrations, models


class Migration(migrations.Migration):

    dependencies = [
        ('coffeLog', '0001_initial'),
    ]

    operations = [
        migrations.AlterField(
            model_name='watersource',
            name='ppm',
            field=models.SmallIntegerField(blank=True, null=True, verbose_name='ppm'),
        ),
    ]
