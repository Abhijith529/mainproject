from django.urls import path
from shop import views
app_name = 'shop'

urlpatterns = [
    path('', views.CategoryView.as_view(), name='category'),
    path('register',views.Register.as_view(),name='register'),
    path('login',views.UserLogin.as_view(),name='login'),
    path('logout',views.UserLogout.as_view(),name='logout'),
    path('product/<int:i>',views.ProductView.as_view(),name='product'),
    path('productdetail/<int:i>',views.ProductDetail.as_view(),name='productdetail'),
    path('addcategory',views.Addcategory.as_view(),name="addcategory"),
    path('addproduct',views.Addproduct.as_view(),name="addproduct"),
    path('StockEdit/<int:i>',views.StockEdit.as_view(),name="edit")

]
