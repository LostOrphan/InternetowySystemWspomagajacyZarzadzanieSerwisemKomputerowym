from django.db import migrations, models


class Migration(migrations.Migration):

    dependencies = [
        ('service', '0011_ticketpart_stock_reserved'),
    ]

    operations = [
        migrations.AddField(
            model_name='ticket',
            name='rejection_reason',
            field=models.CharField(
                blank=True,
                choices=[
                    ('CLIENT_CANCELLED', 'Klient anulował zgłoszenie'),
                    ('ESTIMATE_NOT_ACCEPTED', 'Klient nie zaakceptował kosztorysu'),
                    ('UNREPAIRABLE', 'Firma nie jest w stanie naprawić urządzenia'),
                ],
                max_length=32,
            ),
        ),
        migrations.AddField(
            model_name='ticket',
            name='rejection_details',
            field=models.TextField(blank=True),
        ),
        migrations.AddField(
            model_name='ticket',
            name='rejection_email_sent_at',
            field=models.DateTimeField(blank=True, null=True),
        ),
    ]
