import django.db.models.deletion
from django.db import migrations, models


class Migration(migrations.Migration):

    dependencies = [
        ('brews', '0001_initial'),
        ('water', '0001_initial'),
    ]

    operations = [
        migrations.RenameField(
            model_name='pouring',
            old_name='brew_id',
            new_name='brew',
        ),
        migrations.AlterField(
            model_name='pouring',
            name='brew',
            field=models.ForeignKey(
                blank=True,
                db_column='brew_id',
                null=True,
                on_delete=django.db.models.deletion.PROTECT,
                related_name='pourings',
                to='brews.brewlog',
                verbose_name='заваривание',
            ),
        ),
        migrations.AlterField(
            model_name='brewlog',
            name='water_source',
            field=models.ForeignKey(
                on_delete=django.db.models.deletion.PROTECT,
                related_name='brew_logs',
                to='water.watersource',
                verbose_name='вода',
            ),
        ),
    ]
