from django.urls import path
from . import views


urlpatterns = [
    # path('', views.home, name='home'),
    # path('encoding/', views.encoding_page, name='encoding_form'),
    # path('acquisition/', views.acquisition_search_page, name='acquisition_search'),
    # path('bibliography/', views.bibliography_page, name='bibliography'),
    # path('summary/', views.summary_page, name='summary'),
    # path('profile/', views.profile_page, name='profile'),
    # path('login/', views.login_view, name='login'),
    # path('logout/', views.logout_view, name='logout'),
    # path('export/', views.export_file, name='export_file'),
    # path('algo/', views.algo_result, name='algorithm'),
    # path('full-details/<int:entry_id>/', views.full_details_page, name='full_details'),
    # path('entry_edit/<int:entry_id>/', views.entry_edit, name='entry_edit'),
    # path('delete_entry/<int:entry_id>/', views.delete_entry, name='delete_entry'),

    
    # Core pages
    path('', views.login_view, name='login'),
    path('home/', views.home, name='home'),
    path('profile/', views.login_view, name='profile'),

    # Bibliography workflow
    path('encoding/', views.encoding_page, name='encoding_form'),
    path('encoding/import/', views.encoding_import_page, name='encoding_import_page'),
    path('acquisition-search/', views.acquisition_search_page, name='acquisition_search'),
    path('acquisition-batch-search/', views.acquisition_batch_page, name='acquisition_batch_search'),
    path("acquisition-batch-search/import/", views.acquisition_import_page, name='acquisition_import_search'),
    path('bibliography/', views.bibliography_page, name='generate_bibliography'),
    path('bibliography/<str:course_code>/', views.bibliography_page, name='bibliography_by_course'),
    path('summary/', views.summary_page, name='summary'),
    path('export/', views.export_file, name='export_file'),

    # Algorithmsacquisition-indiv-search
    # path('algo/', views.algo_result, name='algorithm'),

    # Entry management
    path('full-details/<int:entry_id>/', views.full_details_page, name='full_details'),
    path('encoding/<int:entry_id>/', views.entry_edit, name='entry_edit'),
    path('delete_entry/<int:entry_id>/', views.delete_entry, name='delete_entry'),

    # Auth
    path('login/', views.login_view, name='login'),
    path('logout/', views.logout_view, name='logout'),

]


