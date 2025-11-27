from selenium import webdriver
from selenium.webdriver.common.by import By
from selenium.webdriver.common.keys import Keys
from selenium.webdriver.support.ui import WebDriverWait
from selenium.webdriver.support import expected_conditions as EC
import time

driver=webdriver.Chrome()
#botunuzun çalışması için bir tarayıcı oturumu başlatan en kritik komuttur.
video_url="https://www.amazon.com.tr/"
#Botunuzun ziyaret etmesini istediğiniz web sayfasının adresini (URL) saklar.
driver.get(video_url)
#Botun tarayıcıyı kontrol ederek belirli bir adrese gitmesini sağlayan eylem


#aslında SADECE BU KODU YAZIP GEÇİCEKTİK
#driver.find_element(By.ID,"sp-cc-accept").click() 
#AMA TARAYICIDA AÇILINCA ÇEREZ KABUL ET REDDED ÇIKMIYO KOD BUNDAN DOLAYI HATA VERDİ
#BU YÜZDEN DEİK Kİ ÇEREZ YOKSA DEVAMM
try:
    # 10 saniye boyunca çerez kabul butonunun görünür olmasını bekle
    WebDriverWait(driver, 10).until(
        EC.visibility_of_element_located((By.ID, "sp-cc-accept"))
    ).click()
    print(" Çerez butonu tıklandı.")
    
except Exception:
    # Eğer 10 saniyede bulamazsa, hata verme ve devam et
    print("Çerez butonu bulunamadı veya sayfada görünmedi. Devam ediliyor.")
    pass

#şimdi aramaya imleç koyduğumuzda inceleme tuşuna bastık 
#search_box=driver.find_element(By.ID,"twotabsearchtextbox")
#search_box=değişken adı
#driver =Selenium'un kontrol ettiği Chrome penceresini temsil eder
#find_element(BY.ID,"twotabsearchtextbox")= ıd sini verdiğimiz ögeyi bulur 
# 10 saniye boyunca 'twotabsearchtextbox' ID'li öğenin var olmasını bekle
search_box = WebDriverWait(driver, 20).until(
    EC.presence_of_element_located((By.ID, "twotabsearchtextbox"))
)
#ilk kod başta çalışıypdu ama amazon bot olduğumu anladı ve arama kısmını gizledi bu yüzden bulamyaınca hata verdi ama ben beklemesini söyleyen kod yazdım

print("✅ Arama kutusu bulundu.")

#arama yerine klavye yazdırmak 
search_box.send_keys("klavye")
#Selenium'da bir metin giriş alanına (input, textbox) veri göndermek için kullanılan ana fonksiyondur.

#aramaya klavye yazdıktan sonra entere basmamız lazım 
search_box.send_keys(Keys.ENTER)


#filtre kısmına basıcaz
driver.find_element(By.XPATH, "//span[text()='Sıralama ölçütü:']").click()
#bu da en çok satanları açması için
driver.find_element(By.ID,"s-result-sort-select_5").click() 


WebDriverWait(driver, 20).until(
    EC.presence_of_element_located((By.XPATH, "//div[@data-component-type='s-search-result']"))
)

products = driver.find_elements(By.XPATH, "//div[@data-component-type='s-search-result']")

for p in products[:10]:  # ilk 10 ürün
    try:
        product_name = p.find_element(By.TAG_NAME, "h2").text
    except:
        product_name = "İsim bulunamadı"

    try:
        product_price = p.find_element(By.XPATH, ".//span[@class='a-price-whole']").text
    except:
        product_price = "Fiyat yok"

    print("Ürün Adı:", product_name)
    print("Ürün Fiyatı:", product_price)
    print("------")



   





time.sleep(10)
driver.quit()
#tarayıcı kapar 