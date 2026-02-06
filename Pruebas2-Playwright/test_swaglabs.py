import re
from playwright.sync_api import Playwright, expect
from funciones import Funciones_Globales

tiempo = 0.4
ruta = "Imagenes/SauceDemo/"

def test_swaglabs_login(playwright: Playwright) -> None:
    browser = playwright.chromium.launch(headless=False, slow_mo=tiempo)
    context = browser.new_context(viewport={"width": 1500, "height": 900})
    page = context.new_page()
    page.set_default_timeout(10000)
    page.goto("https://www.saucedemo.com/")

    F = Funciones_Globales(page)

    # ✅ Evidencia login page
    F.Validar_url("https://www.saucedemo.com/", tiempo)
    F.Screenshot(ruta + "01_page_login.png", tiempo)

    # --- Login
    F.login_SauceDemo("standard_user", "secret_sauce", ruta + "02_formlogin_filled.png", tiempo)
    
    # F.Texto("//input[@id='user-name']", "standard_user", tiempo)
    # F.Texto("//input[@id='password']", "secret_sauce", tiempo)
    # F.Screenshot(ruta + "02_formlogin_filled.png", tiempo)
    # F.Click("//input[@id='login-button']", tiempo)

    # ✅ Evidencia inventory page
    F.Validar_url("https://www.saucedemo.com/inventory.html", tiempo)
    F.Screenshot(ruta + "03_inventory_page.png", tiempo)

    # --- Agregar producto al carrito
    F.Click("//button[@id='add-to-cart-sauce-labs-backpack']", tiempo)
    F.Screenshot(ruta + "04_product_added_cart.png", tiempo)

    # (opcional) ir al carrito y validar que está el item
    F.Click("//a[@class='shopping_cart_link']", tiempo)
    F.Screenshot(ruta + "05_cart_page.png", tiempo)
    F.Validar_texto("//div[@class='inventory_item_name']", "Sauce Labs Backpack", tiempo)
    F.Screenshot(ruta + "06_cart_validated.png", tiempo)

     # Colocarse en menu hamburguesa
    #F.Click("//button[@id='react-burger-menu-btn']", tiempo)

    F.Screenshot(ruta + "07_menu_hamburguesa_open.png", tiempo)

    # Hacer click en logout
    #F.Click("//a[@id='logout_sidebar_link']", tiempo)
    F.logout_SauceDemo(ruta + "08_menu_hamburguesa_open.png", tiempo)
    
    F.Validar_url("https://www.saucedemo.com/", tiempo)
    # ---un nuevo Login diferente usuario
    F.login_SauceDemo("performance_glitch_user", "secret_sauce", ruta + "09_formlogin_filled.png", tiempo)

    # F.Texto("//input[@id='user-name']", "performance_glitch_user", tiempo)
    # F.Texto("//input[@id='password']", "secret_sauce", tiempo)
    # F.Screenshot(ruta + "08_formlogin_filled.png", tiempo)
    # F.Click("//input[@id='login-button']", tiempo)

    # # Colocarse en menu hamburguesa
    # F.Click("//button[@id='react-burger-menu-btn']", tiempo)
    # F.Screenshot(ruta + "09_menu_hamburguesa_open.png", tiempo)
    # # Hacer click en logout
    # F.Click("//a[@id='logout_sidebar_link']", tiempo)
    F.logout_SauceDemo(ruta + "10_menu_hamburguesa_open.png", tiempo)


    F.Validar_url("https://www.saucedemo.com/", tiempo)
    # # --- Login inicial y eliminar de carrito
    F.login_SauceDemo("standard_user", "secret_sauce", ruta + "11_formlogin_filled.png", tiempo)

    # F.Texto("//input[@id='user-name']", "standard_user", tiempo)
    # F.Texto("//input[@id='password']", "secret_sauce", tiempo)
    # F.Screenshot(ruta + "10_formlogin_filled.png", tiempo)
    # F.Click("//input[@id='login-button']", tiempo)

    F.Validar_url("https://www.saucedemo.com/inventory.html", tiempo)
    F.Screenshot(ruta + "12_inventory_again.png", tiempo)

    F.Click("//button[@id='remove-sauce-labs-backpack']", tiempo)
    F.Screenshot(ruta + "13_product_removed.png", tiempo)

    # # Colocarse en menu hamburguesa
    # F.Click("//button[@id='react-burger-menu-btn']", tiempo)
    # F.Screenshot(ruta + "13_menu_hamburguesa_open.png", tiempo)
    # # Hacer click en logout
    # F.Click("//a[@id='logout_sidebar_link']", tiempo)
    F.logout_SauceDemo(ruta + "14_menu_hamburguesa_open.png", tiempo)

    context.close()
    browser.close()

def test_demoqa_modal_dialogs(playwright: Playwright) -> None:
    browser = playwright.chromium.launch(headless=False, slow_mo=tiempo)
    context = browser.new_context(viewport={"width": 1500, "height": 900})
    page = context.new_page()
    page.set_default_timeout(10000)

    F = Funciones_Globales(page)

    # Ir a la página base (DemoQA)
    page.goto("https://demoqa.com/")

    # 1) Click en "Alerts, Frame & Windows" (menu principal)
    # Tu XPath largo apunta a ese módulo, pero es frágil. Esto es más estable:
    F.Click_text("Alerts, Frame & Windows", tiempo)
    F.Screenshot(ruta + "10_alerts_frame_windows.png", tiempo)

    # 2) Entrar a "Modal Dialogs" (en el panel izquierdo)
    F.Click_text("Modal Dialogs", tiempo)
    F.Screenshot(ruta + "11_modal_dialogs_page.png", tiempo)

    # 3) Click en botón que abre modal grande
    F.Click("//button[@id='showLargeModal']", tiempo)
    F.Screenshot(ruta + "12_large_modal_open.png", tiempo)

    # Validar que el modal se abrió (título visible)
    # Título suele ser "Large Modal"
    F.Validar_texto("//div[@class='modal-title h4']", "Large Modal", tiempo)

    # 4) Cerrar modal con botón
    F.Click("//button[@id='closeLargeModal']", tiempo)
    F.Screenshot(ruta + "13_large_modal_closed.png", tiempo)

    context.close()
    browser.close()

def test_demoqa_practice_form(playwright: Playwright) -> None:
    #browser = playwright.chromium.launch(headless=False, slow_mo=tiempo)
    browser = playwright.chromium.launch(channel="msedge", headless=False, slow_mo=tiempo)

    context = browser.new_context(viewport={"width": 1500, "height": 900})
    page = context.new_page()
    page.set_default_timeout(10000)

    page.goto("https://demoqa.com/automation-practice-form", wait_until="domcontentloaded", timeout=30000)
    
    F = Funciones_Globales(page)

    # ✅ Validaciones iniciales (evidencia)
    F.Validar_url("demoqa.com/automation-practice-form", tiempo)
    F.Screenshot(ruta + "01_pagina_abierta.png", tiempo)

    # --- Datos básicos
    F.Texto("//input[@id='firstName']", "Maria", tiempo)
    F.Texto("//input[@id='lastName']", "Cristina", tiempo)
    F.Texto("//input[@id='userEmail']", "maria@test.com", tiempo)

    # Gender (radio)
    F.Click("//label[@for='gender-radio-2']", tiempo)  # Female
    F.Texto("//input[@id='userNumber']", "9998887776", tiempo)

    # Date of Birth: abrir y escoger día (simple: cambiar el input con fill no funciona siempre)
    F.Click("//input[@id='dateOfBirthInput']", tiempo)
    # Elegir mes y año (son selects reales)
    F.Combo_label("//select[@class='react-datepicker__month-select']", "May", tiempo)
    F.Combo_label("//select[@class='react-datepicker__year-select']", "1998", tiempo)
    # Elegir día 15 (evita días fuera del mes)
    F.Click("//div[contains(@class,'react-datepicker__day') and not(contains(@class,'outside-month')) and text()='15']", tiempo)

    # Subjects (autocomplete)
    F.Texto("//input[@id='subjectsInput']", "Maths", tiempo)
    page.keyboard.press("Enter")

    # Hobbies
    F.Scroll_xy(0, 400, tiempo)
    F.Click("//label[@for='hobbies-checkbox-1']", tiempo)  # Sports

    # Picture (opcional) - poné una imagen real si querés
    # F.Upload_file("//input[@id='uploadPicture']", "ruta/a/tu/archivo.png", tiempo)

    # Address
    F.Texto("//textarea[@id='currentAddress']", "Tegucigalpa, Honduras", tiempo)

    # State y City (NO son <select>, son tipo react-select)
    F.Scroll_xy(0, 600, tiempo)

    # State
    #F.Click("//div[@id='state']//div[contains(@class,'css-1wa3eu0-placeholder') or contains(@class,'css-1hwfws3')]", tiempo)
    F.Click_first("//div[@id='state']//div[contains(@class,'css-1hwfws3')]", tiempo)
    F.Click_text("NCR", tiempo)

    # City
    #F.Click("//div[@id='city']//div[contains(@class,'css-1wa3eu0-placeholder') or contains(@class,'css-1hwfws3')]", tiempo)
    F.Click_first("#city .css-1hwfws3", tiempo)
    F.Click_text("Delhi", tiempo)

    # Screenshot antes de enviar
    F.Screenshot(ruta + "02_form_lleno.png", tiempo)

    # Submit
    F.Click("//button[@id='submit']", tiempo)

    # ✅ Validar modal de confirmación
    expect(page.locator("#example-modal-sizes-title-lg")).to_contain_text("Thanks for submitting the form")
    F.Screenshot(ruta + "03_resultado_modal.png", tiempo)

    context.close()
    browser.close()