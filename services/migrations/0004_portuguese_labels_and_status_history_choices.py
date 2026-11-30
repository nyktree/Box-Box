import decimal

import django.core.validators
import django.db.models.deletion
from django.conf import settings
from django.db import migrations, models


STATUS_CHOICES = [
    ("OPEN", "Aberta"),
    ("WAITING_DIAGNOSIS", "Aguardando diagnóstico"),
    ("WAITING_PARTS", "Aguardando peças"),
    ("IN_MAINTENANCE", "Em manutenção"),
    ("READY", "Pronta para entrega"),
    ("DELIVERED", "Entregue"),
    ("CANCELLED", "Cancelada"),
]


class Migration(migrations.Migration):
    dependencies = [("services", "0003_serviceorder_is_archived")]

    operations = [
        migrations.AlterField(model_name="serviceorder", name="vehicle", field=models.ForeignKey(on_delete=django.db.models.deletion.PROTECT, related_name="service_orders", to="customers.vehicle", verbose_name="veículo")),
        migrations.AlterField(model_name="serviceorder", name="mechanic", field=models.ForeignKey(blank=True, null=True, on_delete=django.db.models.deletion.PROTECT, related_name="assigned_orders", to=settings.AUTH_USER_MODEL, verbose_name="mecânico")),
        migrations.AlterField(model_name="serviceorder", name="attendant", field=models.ForeignKey(on_delete=django.db.models.deletion.PROTECT, related_name="opened_orders", to=settings.AUTH_USER_MODEL, verbose_name="atendente")),
        migrations.AlterField(model_name="serviceorder", name="number", field=models.CharField(blank=True, max_length=16, unique=True, verbose_name="número")),
        migrations.AlterField(model_name="serviceorder", name="opened_at", field=models.DateTimeField(auto_now_add=True, verbose_name="aberta em")),
        migrations.AlterField(model_name="serviceorder", name="expected_delivery", field=models.DateField(blank=True, null=True, verbose_name="previsão de entrega")),
        migrations.AlterField(model_name="serviceorder", name="status", field=models.CharField(choices=STATUS_CHOICES, default="OPEN", max_length=32, verbose_name="situação")),
        migrations.AlterField(model_name="serviceorder", name="entry_mileage", field=models.PositiveIntegerField(default=0, verbose_name="quilometragem de entrada")),
        migrations.AlterField(model_name="serviceorder", name="complaint", field=models.TextField(verbose_name="reclamação")),
        migrations.AlterField(model_name="serviceorder", name="notes", field=models.TextField(blank=True, verbose_name="observações")),
        migrations.AlterField(model_name="serviceorder", name="estimated_value", field=models.DecimalField(decimal_places=2, default=decimal.Decimal("0.00"), max_digits=10, validators=[django.core.validators.MinValueValidator(0)], verbose_name="valor estimado")),
        migrations.AlterField(model_name="serviceorder", name="final_value", field=models.DecimalField(blank=True, decimal_places=2, max_digits=10, null=True, validators=[django.core.validators.MinValueValidator(0)], verbose_name="valor final")),
        migrations.AlterField(model_name="serviceorder", name="completed_at", field=models.DateTimeField(blank=True, null=True, verbose_name="concluída em")),
        migrations.AlterField(model_name="statushistory", name="previous_status", field=models.CharField(choices=STATUS_CHOICES, max_length=32, verbose_name="situação anterior")),
        migrations.AlterField(model_name="statushistory", name="new_status", field=models.CharField(choices=STATUS_CHOICES, max_length=32, verbose_name="nova situação")),
        migrations.AlterField(model_name="damage", name="category", field=models.ForeignKey(on_delete=django.db.models.deletion.PROTECT, related_name="damages", to="services.damagecategory", verbose_name="categoria")),
        migrations.AlterField(model_name="damage", name="title", field=models.CharField(max_length=140, verbose_name="título")),
        migrations.AlterField(model_name="damage", name="symptom", field=models.TextField(verbose_name="sintoma")),
        migrations.AlterField(model_name="damage", name="diagnosis", field=models.TextField(blank=True, verbose_name="diagnóstico")),
        migrations.AlterField(model_name="damage", name="confirmed_cause", field=models.ForeignKey(blank=True, null=True, on_delete=django.db.models.deletion.SET_NULL, related_name="confirmed_damages", to="services.causesuggestion", verbose_name="causa confirmada")),
        migrations.AlterField(model_name="damage", name="custom_cause", field=models.CharField(blank=True, max_length=255, verbose_name="outra causa")),
        migrations.AlterField(model_name="damage", name="severity", field=models.CharField(choices=[("LOW", "Baixa"), ("MEDIUM", "Média"), ("HIGH", "Alta"), ("CRITICAL", "Crítica")], default="MEDIUM", max_length=16, verbose_name="gravidade")),
        migrations.AlterField(model_name="damage", name="resolved", field=models.BooleanField(default=False, verbose_name="resolvida")),
        migrations.AlterField(model_name="part", name="name", field=models.CharField(max_length=140, verbose_name="nome")),
        migrations.AlterField(model_name="part", name="code", field=models.CharField(blank=True, max_length=60, null=True, unique=True, verbose_name="código")),
        migrations.AlterField(model_name="part", name="description", field=models.TextField(blank=True, verbose_name="descrição")),
        migrations.AlterField(model_name="part", name="stock_quantity", field=models.PositiveIntegerField(default=0, verbose_name="quantidade em estoque")),
        migrations.AlterField(model_name="part", name="unit_price", field=models.DecimalField(decimal_places=2, default=decimal.Decimal("0.00"), max_digits=10, validators=[django.core.validators.MinValueValidator(0)], verbose_name="preço unitário")),
        migrations.AlterField(model_name="servicepart", name="damage", field=models.ForeignKey(blank=True, null=True, on_delete=django.db.models.deletion.SET_NULL, related_name="used_parts", to="services.damage", verbose_name="avaria")),
        migrations.AlterField(model_name="servicepart", name="part", field=models.ForeignKey(on_delete=django.db.models.deletion.PROTECT, to="services.part", verbose_name="peça")),
        migrations.AlterField(model_name="servicepart", name="quantity", field=models.PositiveIntegerField(validators=[django.core.validators.MinValueValidator(1)], verbose_name="quantidade")),
        migrations.AlterField(model_name="servicepart", name="unit_price", field=models.DecimalField(decimal_places=2, max_digits=10, validators=[django.core.validators.MinValueValidator(0)], verbose_name="preço unitário")),
    ]
