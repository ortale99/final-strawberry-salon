from django.db import migrations


def add_services(apps, schema_editor):
    Service = apps.get_model("salon", "Service")

    services = [
        ("Haircut", "35.00"),
        ("Hair Coloring", "85.00"),
        ("Manicure", "30.00"),
        ("Pedicure", "40.00"),
        ("Gel Nails", "45.00"),
        ("Facial", "55.00"),
        ("Eyebrow Wax", "15.00"),
        ("Lash Extensions", "90.00"),
    ]

    for name, price in services:
        Service.objects.get_or_create(
            name=name,
            defaults={"price": price}
        )


class Migration(migrations.Migration):

    dependencies = [
        ("salon", "0001_initial"),
    ]

    operations = [
        migrations.RunPython(
            add_services,
            migrations.RunPython.noop
        ),
    ]
