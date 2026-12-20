from django.db import migrations


class Migration(migrations.Migration):

    dependencies = [
        ('coffeLog', '0002_alter_watersource_ppm'),
    ]

    operations = [
        migrations.RemoveField(
            model_name='Pouring',
            name='pour_number'
        ),
    ]
