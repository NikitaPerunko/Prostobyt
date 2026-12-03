from django.contrib import admin
from .models import Category, Product, ProductImage, Store, Inventory, Booking, BookingItem


class ProductImageInline(admin.TabularInline):
    model = ProductImage
    extra = 1

@admin.register(Product)
class ProductAdmin(admin.ModelAdmin):
    inlines = [ProductImageInline]

@admin.register(Category)
class CategoryAdmin(admin.ModelAdmin):
    list_display = ('name', 'parent', 'is_active', 'created_at')
    list_filter = ('is_active',)
    search_fields = ('name',)
    prepopulated_fields = {'slug': ('name',)}

@admin.register(Store)
class StoreAdmin(admin.ModelAdmin):
    list_display = ('name', 'address', 'is_active', 'created_at')
    list_filter = ('is_active',)
    search_fields = ('name', 'address')

@admin.register(Inventory)
class InventoryAdmin(admin.ModelAdmin):
    list_display = (
        'product',
        'store',
        'stock_quantity',
        'reserved_quantity',
        'available_quantity',
        'updated_at',
    )
    list_filter = ('store',)
    search_fields = ('product__name',)

class BookingItemInline(admin.TabularInline):
    model = BookingItem
    extra = 1

@admin.register(Booking)
class BookingAdmin(admin.ModelAdmin):
    inlines = [BookingItemInline]

    list_display = (
        'id',
        'customer',
        'guest_name',
        'guest_phone',
        'store',
        'status',
        'created_at',
        'expires_at',
    )

    list_filter = ('status', 'store')

    search_fields = (
        'guest_name',
        'guest_phone',
        'customer__email',
    )

    readonly_fields = ('created_at', 'updated_at')