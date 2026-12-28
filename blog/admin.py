from django.contrib import admin

from .models import Post


@admin.register(Post)
class PostAdmin(admin.ModelAdmin):
    list_display = ("titulo", "slug", "status", "autor", "data_criacao")
    list_filter = ("status", "autor", "data_criacao")
    prepopulated_fields = {"slug": ("titulo",)}
    search_fields = ("titulo", "conteudo")
    ordering = ("-data_criacao",)
    readonly_fields = ("data_criacao",)
