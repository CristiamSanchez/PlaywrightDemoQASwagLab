import re
import time
from playwright.sync_api import Page, expect,Playwright, sync_playwright

class Funciones_Globales:
    #Constructor Iniciador
    def __init__(self,page):
        self.page=page
        
    def Esperar(self,tiempo=0.5):
        time.sleep(tiempo)
        
    def Scroll_xy(self,x,y,tiempo=0.5):
        self.page.mouse.wheel(x,y)
        time.sleep(tiempo)
        
    def Texto(self,selector,texto,tiempo=0.5):
        t=self.page.locator(selector)
        expect(t).to_be_visible()
        expect(t).to_be_enabled()
        expect(t).to_be_empty()
        t.highlight()
        t.fill(texto)
        time.sleep(tiempo)
        
    def Texto_img(self,selector,texto,ruta,tiempo=0.5):
        t=self.page.locator(selector)
        expect(t).to_be_visible()
        expect(t).to_be_enabled()
        expect(t).to_be_empty()
        t.highlight()
        t.fill(texto)
        self.page.screenshot(path=ruta)
        time.sleep(tiempo)
        
    def Click(self,selector,tiempo=0.5):
        t=self.page.locator(selector)
        expect(t).to_be_visible()
        expect(t).to_be_enabled()
        t.highlight()
        t.click()
        time.sleep(tiempo)
        
    def Click_img(self,selector,ruta,tiempo=0.5):
        t=self.page.locator(selector)
        expect(t).to_be_visible()
        expect(t).to_be_enabled()
        t.highlight()
        t.click()
        self.page.screenshot(path=ruta)
        time.sleep(tiempo)
        
    def Click_first(self,selector,tiempo=0.5):
        self.page.locator(selector).first.click()
        time.sleep(tiempo)
        
    def Combo_value(self,selector,valor,tiempo=0.5):
        t=self.page.locator(selector)
        expect(t).to_be_visible()
        expect(t).to_be_enabled()
        t.highlight()
        t.select_option(valor)
        time.sleep(tiempo)
        
    def Combo_value_img(self,selector,valor,ruta,tiempo=0.5):
        t=self.page.locator(selector)
        expect(t).to_be_visible()
        expect(t).to_be_enabled()
        t.highlight()
        t.select_option(valor)
        self.page.screenshot(path=ruta)
        time.sleep(tiempo)
        
    def Combo_label(self,selector,valor,tiempo=0.5):
        t=self.page.locator(selector)
        expect(t).to_be_visible()
        expect(t).to_be_enabled()
        t.highlight()
        t.select_option(label=valor)
        time.sleep(tiempo)
        
    def Combo_label_img(self,selector,valor,ruta,tiempo=0.5):
        t=self.page.locator(selector)
        expect(t).to_be_visible()
        expect(t).to_be_enabled()
        t.highlight()
        t.select_option(label=valor)
        self.page.screenshot(path=ruta)
        time.sleep(tiempo)
        
    def Validar_titulo_pagina(self,texto,tiempo=0.5):
        expect(self.page).to_have_title(texto)
        time.sleep(tiempo)
        
    def Validar_url(self,texto,tiempo=0.5):
        expect(self.page).to_have_url(re.compile(texto))
        time.sleep(tiempo)
        
    def Validar_texto(self,selector,texto,tiempo=0.5):
        t=self.page.locator(selector)
        expect(t).to_contain_text(texto)
        time.sleep(tiempo)
        
    def Validar_texto_img(self,selector,texto,ruta,tiempo=0.5):
        t=self.page.locator(selector)
        expect(t).to_contain_text(texto)
        self.page.screenshot(path=ruta)
        time.sleep(tiempo)
        
    def Mouse_xy(self,x,y,tiempo=0.5):
        self.page.mouse.click(x,y)
        time.sleep(tiempo)
        
    def Tab(self,tiempo=0.5):
        self.page.keyboard.press("Tab")
        time.sleep(tiempo)
        
    
    def Upload_file(self,selector,archivo,tiempo=0.5):
        self.page.locator(selector).set_input_files(archivo)
        time.sleep(tiempo)
        
    def Upload_file_img(self,selector,archivo,ruta,tiempo=0.5):
        self.page.locator(selector).set_input_files(archivo)
        self.page.screenshot(path=ruta)
        time.sleep(tiempo)
        
    def Upload_file_remove(self,selector,tiempo=0.5):
        self.page.locator(selector).set_input_files([])
        time.sleep(tiempo)
        
    #Error
    def Validar_Texto(self,selector,tiempo=0.5):
        t=self.page.locator(selector)
        expect(t).to_be_visible()
        expect(t).to_be_enabled()
        t.wait_for()
        t.inner_text()
        print(t)
        t.highlight()        
        time.sleep(tiempo)
        return t

    
    def Screenshot(self, ruta, tiempo=0.5):
        self.page.screenshot(path=ruta, full_page=True)
        time.sleep(tiempo)

    def Click_text(self, texto, tiempo=0.5):
        t = self.page.get_by_text(texto, exact=True)
        expect(t).to_be_visible()
        t.highlight()
        t.click()
        time.sleep(tiempo)


    def login_SauceDemo(self, user, pwd, ruta_screenshot=None, tiempo=0.5):
        self.Texto("//input[@id='user-name']", user, tiempo)
        self.Texto("//input[@id='password']", pwd, tiempo)
        if ruta_screenshot:
            self.Screenshot(ruta_screenshot, tiempo)
        self.Click("//input[@id='login-button']", tiempo)
        self.Validar_url("https://www.saucedemo.com/inventory.html", tiempo)


    def logout_SauceDemo(self, ruta_screenshot=None, tiempo=0.5):
        # 1) abrir menú hamburguesa
        self.Click("//button[@id='react-burger-menu-btn']", tiempo)
        # 2) (opcional) screenshot ya con el menú abierto
        if ruta_screenshot:
            self.Screenshot(ruta_screenshot, tiempo)
        # 3) click en logout
        self.Click("//a[@id='logout_sidebar_link']", tiempo)
        # 4) validar que regresó al login
        self.Validar_url("https://www.saucedemo.com/", tiempo)


        
        
 
        
    
        