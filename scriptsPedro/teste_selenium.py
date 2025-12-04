from selenium import webdriver
from selenium.webdriver.common.by import By
from selenium.webdriver.support.ui import WebDriverWait
from selenium.webdriver.support import expected_conditions as EC
from selenium.webdriver.chrome.options import Options
import time

class TestSeleniumSystem:
    def __init__(self, url):
        self.url = url
        chrome_options = Options()
        self.driver = webdriver.Chrome(options=chrome_options)
        self.wait = WebDriverWait(self.driver, 10)

    def open_page(self):
        time.sleep(1)
        self.driver.get(self.url)
        print(f"✅ Página aberta: {self.url}")
        time.sleep(1)

    def close(self):
        time.sleep(1)
        self.driver.quit()
        print("🔚 Navegador fechado\n")
        time.sleep(1)

    def test_1_fluxo_perfeito(self):
        print("\n" + "="*60)
        print("🧪 TESTE 1: FLUXO PERFEITO (DEVE PASSAR)")
        print("="*60)

        try:
            self.open_page()

            print("📝 Preenchendo credenciais válidas...")
            time.sleep(1)

            username = self.driver.find_element(By.ID, "username")
            password = self.driver.find_element(By.ID, "password")

            username.send_keys("admin")
            password.send_keys("1234")
            time.sleep(1)

            login_btn = self.driver.find_element(By.ID, "loginBtn")
            time.sleep(1)
            login_btn.click()
            print("✅ Login realizado")

            self.wait.until(EC.visibility_of_element_located((By.ID, "scrollBtn")))
            print("✅ Tela principal carregada")
            time.sleep(1)

            scroll_btn = self.driver.find_element(By.ID, "scrollBtn")
            scroll_btn.click()

            message_field = self.driver.find_element(By.ID, "message")
            time.sleep(1)
            message_field.send_keys("Teste automatizado com sucesso!")
            print("✅ Mensagem preenchida")

            submit_btn = self.driver.find_element(By.ID, "submitBtn")
            time.sleep(1)
            submit_btn.click()
            print("✅ Formulário enviado")
            time.sleep(2)

            self.wait.until(EC.visibility_of_element_located((By.ID, "successPage")))

            success_text = self.driver.find_element(By.CLASS_NAME, "success-text").text
            assert "Testes feitos com sucesso!" in success_text

            print("✅ TESTE 1 PASSOU!")
            print(f"   Mensagem exibida: '{success_text}'")

        except Exception as e:
            print(f"❌ TESTE 1 FALHOU: {str(e)}")
        finally:
            self.close()

    #######################################################################
    # 🧪 TESTE 2: FALHA NO LOGIN
    #######################################################################
    def test_2_falha_login(self):
        print("\n" + "="*60)
        print("🧪 TESTE 2: FALHA NO LOGIN (DEVE FALHAR)")
        print("="*60)

        try:
            self.open_page()

            print("📝 Preenchendo credenciais INVÁLIDAS...")
            time.sleep(1)

            username = self.driver.find_element(By.ID, "username")
            password = self.driver.find_element(By.ID, "password")

            username.send_keys("admin")
            password.send_keys("senhaerrada")
            time.sleep(1)

            login_btn = self.driver.find_element(By.ID, "loginBtn")
            login_btn.click()
            print("✅ Login tentado com credenciais inválidas")
            time.sleep(2)

            self.wait.until(EC.visibility_of_element_located((By.ID, "failurePage")))
            time.sleep(1)

            failure_text = self.driver.find_element(By.CLASS_NAME, "failure-text").text
            assert "Testes falharam" in failure_text

            print("✅ TESTE 2 PASSOU!")
            print(f"   Mensagem exibida: '{failure_text}'")

        except Exception as e:
            print(f"❌ TESTE 2 FALHOU: {str(e)}")
        finally:
            time.sleep(1)
            self.close()

    #######################################################################
    # 🧪 TESTE 3: MENSAGEM VAZIA
    #######################################################################
    def test_3_mensagem_vazia(self):
        print("\n" + "="*60)
        print("🧪 TESTE 3: MENSAGEM VAZIA (DEVE FALHAR)")
        print("="*60)

        try:
            self.open_page()

            print("📝 Realizando login...")

            username = self.driver.find_element(By.ID, "username")
            time.sleep(0.5)
            password = self.driver.find_element(By.ID, "password")
            time.sleep(1)

            username.send_keys("admin")
            password.send_keys("1234")

            login_btn = self.driver.find_element(By.ID, "loginBtn")
            time.sleep(1)
            login_btn.click()
            print("✅ Login realizado")

            scroll_btn = self.driver.find_element(By.ID, "scrollBtn")
            scroll_btn.click()
            print("✅ Scroll realizado")
            time.sleep(2)

            print("⚠️ Deixando campo de mensagem VAZIO")

            submit_btn = self.driver.find_element(By.ID, "submitBtn")
            time.sleep(1)
            submit_btn.click()
            print("✅ Formulário enviado sem mensagem")
            time.sleep(2)

            self.wait.until(EC.visibility_of_element_located((By.ID, "failurePage")))
            failure_text = self.driver.find_element(By.CLASS_NAME, "failure-text").text

            assert "Testes falharam" in failure_text

            print("✅ TESTE 3 PASSOU!")
            print(f"   Mensagem: '{failure_text}'")

        except Exception as e:
            print(f"❌ TESTE 3 FALHOU: {str(e)}")
        finally:
            self.close()

    #######################################################################
    # 🧪 TESTE 4: MENSAGEM 'erro no endpoint!!'
    #######################################################################
    def test_4_mensagem_erro_endpoint(self):
        print("\n" + "="*60)
        print("🧪 TESTE 4: MENSAGEM 'erro no endpoint!!'")
        print("="*60)

        try:
            self.open_page()

            print("📝 Realizando login...")
            time.sleep(1)

            username = self.driver.find_element(By.ID, "username")
            password = self.driver.find_element(By.ID, "password")
            username.send_keys("admin")
            password.send_keys("1234")
            time.sleep(1)

            login_btn = self.driver.find_element(By.ID, "loginBtn")
            login_btn.click()
            print("✅ Login realizado")
            time.sleep(2)

            scroll_btn = self.driver.find_element(By.ID, "scrollBtn")
            scroll_btn.click()
            print("✅ Scroll realizado")
            time.sleep(2)

            message_field = self.driver.find_element(By.ID, "message")
            message_field.send_keys("erro no endpoint!!")
            print("✅ Mensagem 'erro no endpoint!!' preenchida")
            time.sleep(1)

            submit_btn = self.driver.find_element(By.ID, "submitBtn")
            time.sleep(1)
            submit_btn.click()
            print("✅ Formulário enviado")
            time.sleep(3)

            # Tenta página de sucesso
            try:
                success_page = self.driver.find_element(By.ID, "successPage")
                if success_page.is_displayed():
                    print("⚠️ SUCESSO exibido (API retornou OK ou timeout).")
            except:
                pass

            # Tenta página de falha
            try:
                failure_page = self.driver.find_element(By.ID, "failurePage")
                if failure_page.is_displayed():
                    failure_text = self.driver.find_element(By.CLASS_NAME, "failure-text").text
                    print("❌ FALHA exibida pela API")
                    print(f"   Mensagem: {failure_text}")
            except:
                pass

            print("\n💡 Depende da API: ela está configurada com endpoint errado.")

        except Exception as e:
            print(f"❌ TESTE 4 FALHOU: {str(e)}")
        finally:
            self.close()


if __name__ == "__main__":

    URL = "http://localhost:5500/sistema-testes.html"

    print("🎯 INICIANDO BATERIA DE TESTES SELENIUM")

    # TestSeleniumSystem(URL).test_1_fluxo_perfeito()

    # TestSeleniumSystem(URL).test_2_falha_login()

    # TestSeleniumSystem(URL).test_3_mensagem_vazia()

    TestSeleniumSystem(URL).test_4_mensagem_erro_endpoint()

    print("\n" + "="*60)
    print("🏁 BATERIA DE TESTES CONCLUÍDA!")
    print("="*60)
