from django.db import migrations, models


class Migration(migrations.Migration):

    initial = True

    dependencies = []

    operations = [
        migrations.CreateModel(
            name='Receita',
            fields=[
                ('id', models.BigAutoField(auto_created=True, primary_key=True, serialize=False, verbose_name='ID')),
                ('nome', models.CharField(max_length=60)),
                ('tipo', models.CharField(choices=[('doce', '🍰 Doce'), ('salgado', '🥪 Salgado'), ('bebida', '🥤 Bebida')], max_length=10)),
                ('tempo_preparo', models.PositiveIntegerField(default=30)),
                ('porcoes', models.PositiveIntegerField(default=4)),
                ('ingredientes', models.TextField()),
                ('modo_preparo', models.TextField()),
                ('vezes_feita', models.PositiveIntegerField(default=0)),
            ],
            options={
                'verbose_name': 'receita',
                'verbose_name_plural': 'receitas',
            },
        ),
    ]
