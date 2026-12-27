import django.db.models.deletion
from django.db import migrations, models


class Migration(migrations.Migration):

    dependencies = [
        ('brews', '0002_align_schema_with_docs'),
    ]

    operations = [
        migrations.AlterField(
            model_name='pouring',
            name='brew',
            field=models.ForeignKey(
                db_column='brew_id',
                on_delete=django.db.models.deletion.PROTECT,
                related_name='pourings',
                to='brews.brewlog',
                verbose_name='заваривание',
            ),
        ),
    ]
