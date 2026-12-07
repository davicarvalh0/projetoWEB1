from django.db import migrations


PRODUCT_PHOTOS = {
    "Uramaki Salmão": "produtos/uramaki-salmao.jpg",
    "Uramaki Kani": "produtos/uramaki-kani.jpg",
    "Hossomaki Salmão": "produtos/hosomaki-salmao.jpg",
    "Hossomaki Pepino": "produtos/hosomaki-pepino.jpg",
    "Temaki Salmão": "produtos/temaki-salmao.jpg",
    "Temaki Manga": "produtos/temaki-manga.jpg",
    "Sashimi Salmão": "produtos/sashimi-salmao.jpg",
    "Sashimi Atum": "produtos/sashimi-atum.jpg",
    "Hot Roll": "produtos/hot-roll.jpg",
}


def assign_product_photos(apps, schema_editor):
    Produto = apps.get_model("cardapio", "Produto")
    database = schema_editor.connection.alias

    for nome, foto in PRODUCT_PHOTOS.items():
        Produto.objects.using(database).filter(nome=nome).update(foto=foto)


def clear_product_photos(apps, schema_editor):
    Produto = apps.get_model("cardapio", "Produto")
    database = schema_editor.connection.alias

    Produto.objects.using(database).filter(
        foto__in=PRODUCT_PHOTOS.values()
    ).update(foto="")


class Migration(migrations.Migration):
    dependencies = [
        ("cardapio", "0002_produto_foto"),
    ]

    operations = [
        migrations.RunPython(assign_product_photos, clear_product_photos),
    ]
