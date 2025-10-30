from rest_framework.filters import OrderingFilter
from django.db.models.functions  import Length

class CustomOrderingFilter(OrderingFilter):
    def filter_queryset(self, request, queryset, view):
        ordering = self.get_ordering(request, queryset, view)
        if not ordering:
            return queryset

        # проверяем кастомное поле "title_length"
        new_ordering = []
        for field in ordering:
            if field.lstrip('-') == 'title_length':
                # добавляем аннотацию в queryset
                queryset = queryset.annotate(title_length=Length('title'))
                new_ordering.append(field)
            else:
                new_ordering.append(field)

        return queryset.order_by(*new_ordering)
