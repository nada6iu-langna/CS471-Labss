from django.urls import path
from . import views

urlpatterns = [
    path('', views.index, name='books.index'),
    path('index2/<int:val1>/', views.index2),
    path('list_books/', views.list_books, name='books.list_books'),
    path('<int:bookId>/', views.viewbook, name='books.view_one_book'),
    path('aboutus/', views.aboutus, name='books.aboutus'),
    path('html5/links/', views.links, name='books.links'),
    # Lab 5 - Task 2
path('html5/text/formatting/', views.formatting, name='books.formatting'),
# Lab 5 - Task 3
path('html5/listing/', views.listing, name='books.listing'),
path('html5/tables/', views.tables, name='books.tables'),
path('search/', views.search, name='books.search'),
path('simple/query/', views.simple_query, name='books.simple_query'),
path('complex/query/', views.complex_query, name='books.complex_query'),
# Lab 8 - Task 1
path('lab8/task1/', views.lab8_task1, name='books.lab8_task1'),
# Lab 8 - Task 2
path('lab8/task2/', views.lab8_task2, name='books.lab8_task2'),
# Lab 8 - Task 3
path('lab8/task3/', views.lab8_task3, name='books.lab8_task3'),
# Lab 8 - Task 4
path('lab8/task4/', views.lab8_task4, name='books.lab8_task4'),
# Lab 8 - Task 5
path('lab8/task5/', views.lab8_task5, name='books.lab8_task5'),
path('lab8/task7/', views.lab8_task7, name='books.lab8_task7'),
path('lab9/task1/', views.lab9_task1, name='books.lab9_task1'),
path('lab9/task2/', views.lab9_task2, name='books.lab9_task2'),
path('lab9/task3/', views.lab9_task3, name='books.lab9_task3'),
path('lab9/task4/', views.lab9_task4, name='books.lab9_task4'),
path('lab9/task5/', views.lab9_task5, name='books.lab9_task5'),
path('lab9/task6/', views.lab9_task6, name='books.lab9_task6'),
path('lab9_part1/listbooks', views.listbooks, name='books.listbooks'),
path('lab9_part1/addbook', views.addbook, name='books.addbook'),
path('lab9_part1/editbook/<int:id>', views.editbook, name='books.editbook'),
path('lab9_part1/deletebook/<int:id>', views.deletebook, name='books.deletebook'),
path('lab9_part2/listbooks', views.listbooks_part2, name='books.listbooks_part2'),
path('lab9_part2/addbook', views.addbook_part2, name='books.addbook_part2'),
path('lab9_part2/editbook/<int:id>', views.editbook_part2, name='books.editbook_part2'),
path('lab9_part2/deletebook/<int:id>', views.deletebook_part2, name='books.deletebook_part2'),
# Lab 11 - Task 1
path('lab11_task1/liststudents', views.liststudents, name='books.lab11_task1_liststudents'),
path('lab11_task1/addstudent', views.addstudent, name='books.lab11_task1_addstudent'),
path('lab11_task1/editstudent/<int:id>', views.editstudent, name='books.lab11_task1_editstudent'),
path('lab11_task1/deletestudent/<int:id>', views.deletestudent, name='books.lab11_task1_deletestudent'),
# Lab 11 - Task 2
path('lab11_task2/liststudents', views.liststudents_task2, name='books.lab11_task2_liststudents'),
path('lab11_task2/addstudent', views.addstudent_task2, name='books.lab11_task2_addstudent'),
path('lab11_task2/editstudent/<int:id>', views.editstudent_task2, name='books.lab11_task2_editstudent'),
path('lab11_task2/deletestudent/<int:id>', views.deletestudent_task2, name='books.lab11_task2_deletestudent'),
# Lab 11 - Task 3
path('lab11_task3/listproducts', views.listproducts, name='books.lab11_task3_listproducts'),
path('lab11_task3/addproduct', views.addproduct, name='books.lab11_task3_addproduct'),
path('lab11_task3/editproduct/<int:id>', views.editproduct, name='books.lab11_task3_editproduct'),
path('lab11_task3/deleteproduct/<int:id>', views.deleteproduct, name='books.lab11_task3_deleteproduct'),
]