# Generated migration for Energym Fitness Club Management System

from django.conf import settings
from django.db import migrations, models
import django.db.models.deletion


class Migration(migrations.Migration):

    initial = True

    dependencies = [
        migrations.swappable_dependency(settings.AUTH_USER_MODEL),
    ]

    operations = [
        # ── Category ────────────────────────────────────────────────────────
        migrations.CreateModel(
            name='Category',
            fields=[
                ('id',   models.BigAutoField(auto_created=True, primary_key=True, serialize=False, verbose_name='ID')),
                ('name', models.CharField(max_length=100, verbose_name='Category Name')),
            ],
            options={'verbose_name_plural': 'Categories'},
        ),

        # ── Package ─────────────────────────────────────────────────────────
        migrations.CreateModel(
            name='Package',
            fields=[
                ('id',             models.BigAutoField(auto_created=True, primary_key=True, serialize=False, verbose_name='ID')),
                ('name',           models.CharField(max_length=200, verbose_name='Package Name')),
                ('price',          models.DecimalField(decimal_places=2, max_digits=10, verbose_name='Original Price')),
                ('discount_price', models.DecimalField(decimal_places=2, max_digits=10, verbose_name='Discounted Price')),
                ('description',    models.TextField(blank=True, verbose_name='Package Description')),
                ('video',          models.CharField(blank=True, max_length=500, verbose_name='Video URL / Embed Code')),
                ('image',          models.ImageField(blank=True, null=True, upload_to='packages/', verbose_name='Package Image')),
                ('months',         models.PositiveIntegerField(default=1, verbose_name='Duration (months)')),
                ('category',       models.ForeignKey(blank=True, null=True, on_delete=django.db.models.deletion.SET_NULL,
                                                     related_name='packages', to='gym.category')),
            ],
            options={'verbose_name': 'Package', 'verbose_name_plural': 'Packages'},
        ),

        # ── UserProfile ──────────────────────────────────────────────────────
        migrations.CreateModel(
            name='UserProfile',
            fields=[
                ('id',       models.BigAutoField(auto_created=True, primary_key=True, serialize=False, verbose_name='ID')),
                ('gender',   models.CharField(choices=[('Male', 'Male'), ('Female', 'Female')], default='Male', max_length=10)),
                ('phone',    models.CharField(max_length=15)),
                ('pfitness', models.CharField(
                    choices=[('Lose weight', 'Lose Weight'), ('Build muscle', 'Build Muscle'),
                             ('Maintain fitness', 'Maintain Fitness'), ('Improve flexibility', 'Improve Flexibility')],
                    default='Maintain fitness', max_length=30, verbose_name='Fitness Goal')),
                ('typefood', models.CharField(
                    choices=[('Veg', 'Vegetarian'), ('Non Veg', 'Non-Vegetarian')],
                    default='Veg', max_length=10, verbose_name='Food Type')),
                ('rate',     models.CharField(
                    choices=[('Beginner', 'Beginner'), ('Intermediate', 'Intermediate'), ('Pro', 'Pro')],
                    default='Beginner', max_length=20, verbose_name='Current Fitness Level')),
                ('height',   models.FloatField(default=0.0, help_text='Height in metres')),
                ('weight',   models.FloatField(default=0.0, help_text='Weight in kg')),
                ('food',     models.TextField(blank=True, null=True, verbose_name='Diet Recommendation')),
                ('user',     models.OneToOneField(on_delete=django.db.models.deletion.CASCADE,
                                                  related_name='profile', to=settings.AUTH_USER_MODEL)),
            ],
            options={'verbose_name': 'User Profile', 'verbose_name_plural': 'User Profiles'},
        ),

        # ── CartItem ─────────────────────────────────────────────────────────
        migrations.CreateModel(
            name='CartItem',
            fields=[
                ('id',         models.BigAutoField(auto_created=True, primary_key=True, serialize=False, verbose_name='ID')),
                ('quantity',   models.PositiveIntegerField(default=1)),
                ('date_added', models.DateField(auto_now_add=True)),
                ('time_added', models.TimeField(auto_now_add=True)),
                ('status',     models.CharField(
                    choices=[('Order Placed', 'Order Placed'), ('Processing', 'Processing'), ('Completed', 'Completed')],
                    default='Order Placed', max_length=20)),
                ('paid',       models.BooleanField(default=False)),
                ('package',    models.ForeignKey(on_delete=django.db.models.deletion.CASCADE,
                                                 related_name='cart_items', to='gym.package')),
                ('user',       models.ForeignKey(on_delete=django.db.models.deletion.CASCADE,
                                                 related_name='cart_items', to=settings.AUTH_USER_MODEL)),
            ],
            options={'verbose_name': 'Cart Item', 'verbose_name_plural': 'Cart Items'},
        ),

        # ── Address ──────────────────────────────────────────────────────────
        migrations.CreateModel(
            name='Address',
            fields=[
                ('id',      models.BigAutoField(auto_created=True, primary_key=True, serialize=False, verbose_name='ID')),
                ('address', models.TextField(verbose_name='Address')),
                ('user',    models.ForeignKey(on_delete=django.db.models.deletion.CASCADE,
                                              related_name='addresses', to=settings.AUTH_USER_MODEL)),
            ],
            options={'verbose_name_plural': 'Addresses'},
        ),

        # ── Feedback ─────────────────────────────────────────────────────────
        migrations.CreateModel(
            name='Feedback',
            fields=[
                ('id',         models.BigAutoField(auto_created=True, primary_key=True, serialize=False, verbose_name='ID')),
                ('feedback',   models.TextField(verbose_name='Feedback')),
                ('created_at', models.DateTimeField(auto_now_add=True)),
                ('user',       models.ForeignKey(on_delete=django.db.models.deletion.CASCADE,
                                                 related_name='feedbacks', to=settings.AUTH_USER_MODEL)),
            ],
            options={'verbose_name_plural': 'Feedbacks', 'ordering': ['-created_at']},
        ),
    ]
