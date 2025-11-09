from django.db import models

from core.models import PublishedModel


class Category(PublishedModel):
    title = models.CharField(
        max_length=256,
        verbose_name='Tiêu đề'
    )
    slug = models.SlugField(
        max_length=64,
        unique=True,
        verbose_name='Văn bản dạng Slug'
    )
    output_order = models.PositiveSmallIntegerField(
        default=100,
        verbose_name='Thứ tự hiển thị'
    )

    class Meta:
        verbose_name = 'Danh mục'
        verbose_name_plural = 'Danh mục'

    def __str__(self):
        return self.title


class Topping(PublishedModel):
    title = models.CharField(
        max_length=256,
        verbose_name='Tiêu đề'
    )
    slug = models.SlugField(
        max_length=64,
        unique=True,
        verbose_name='Văn bản dạng Slug'
    )

    class Meta:
        verbose_name = 'Lớp phủ kem'
        verbose_name_plural = 'Lớp phủ kem'

    def __str__(self):
        return self.title


class Wrapper(PublishedModel):
    title = models.CharField(
        max_length=256,
        verbose_name='Tiêu đề',
        help_text='Tên vỏ kem duy nhất, không quá 256 ký tự'
    )

    class Meta:
        verbose_name = 'Vỏ giấy kem'
        verbose_name_plural = 'Vỏ giấy kem'

    def __str__(self):
        return self.title


class IceCream(PublishedModel):
    title = models.CharField(
        max_length=256,
        verbose_name='Tiêu đề'
    )
    description = models.TextField(verbose_name='Mô tả')
    wrapper = models.OneToOneField(
        Wrapper,
        on_delete=models.SET_NULL,
        related_name='ice_cream',
        null=True,
        blank=True,
    )
    category = models.ForeignKey(
        Category,
        on_delete=models.CASCADE,
        related_name='ice_creams',
    )
    toppings = models.ManyToManyField(Topping)
    is_on_main = models.BooleanField(
        default=False,
        verbose_name='Đã xuất bản lên trang chủ'
    )

    class Meta:
        verbose_name = 'Kem'
        verbose_name_plural = 'Kem'

    def __str__(self):
        return self.title
