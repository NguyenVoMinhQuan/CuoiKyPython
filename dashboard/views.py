from django.shortcuts import render, redirect
from django.contrib import messages
from django.contrib.admin.views.decorators import staff_member_required
from users.models import User
from products.models import Product, Category
from cart.models import Cart, CartItem
from orders.models import Order, OrderItem
import openpyxl


# Đảm bảo người dùng phải là staff để truy cập dashboard
@staff_member_required
def dashboard_home(request):
    total_users = User.objects.count()
    total_products = Product.objects.count()
    total_orders = Order.objects.count()

    context = {
        'total_users': total_users,
        'total_products': total_products,
        'total_orders': total_orders,
    }
    return render(request, 'dashboard/home.html', context)

@staff_member_required
def dashboard_users(request):
    users = User.objects.all().order_by('username')
    context = {'users': users}
    return render(request, 'dashboard/users.html', context)

@staff_member_required
def dashboard_products(request):
    products = Product.objects.all().order_by('name')
    categories = Category.objects.all() # Để lọc theo category
    context = {'products': products, 'categories': categories}
    return render(request, 'dashboard/products.html', context)

@staff_member_required
def dashboard_cart_management(request):
    # Hiển thị các giỏ hàng hiện có để quản lý
    carts = Cart.objects.all().order_by('-updated_at')
    context = {'carts': carts}
    return render(request, 'dashboard/cart_management.html', context)

@staff_member_required
def dashboard_orders_management(request):
    # Hiển thị các đơn hàng hiện có để quản lý
    orders = Order.objects.all().order_by('-created_at')
    context = {'orders': orders}
    return render(request, 'dashboard/orders_management.html', context)


@staff_member_required
def import_products_from_excel(request):
    if request.method == 'POST':
        excel_file = request.FILES.get('excel_file')
        if not excel_file or not excel_file.name.endswith(('.xls', '.xlsx')):
            messages.error(request, "Vui lòng chọn một tệp Excel hợp lệ (.xls, .xlsx).")
            return redirect('dashboard:import_products_excel')

        try:
            workbook = openpyxl.load_workbook(excel_file)
            sheet = workbook.active

            # Giả định các cột: Name, Price, Description, Stock, Category
            for row in sheet.iter_rows(min_row=2, values_only=True):
                product_name = row[0]
                if not product_name:
                    continue  # Bỏ qua hàng nếu không có tên sản phẩm

                # Lấy hoặc tạo category
                category = None
                if len(row) > 4 and row[4]:
                    category, _ = Category.objects.get_or_create(name=row[4])

                # Cập nhật hoặc tạo mới sản phẩm
                Product.objects.update_or_create(
                    name=product_name,
                    defaults={
                        'price': row[1],
                        'description': row[2],
                        'stock': row[3] if len(row) > 3 else 0,
                        'category': category
                    }
                )

            messages.success(request, "Dữ liệu sản phẩm đã được nhập thành công!")
            return redirect('dashboard:products')

        except Exception as e:
            messages.error(request, f"Đã xảy ra lỗi khi nhập dữ liệu: {e}")
            return redirect('dashboard:import_products_excel')

    return render(request, 'dashboard/ExcelProductImportTemplate.html')