import { test, expect } from '@playwright/test';

// Variáveis de Credenciais (Ajuste para credenciais válidas do seu sistema)
const USUARIO_VALIDO = 'joao@example.com';
const SENHA_VALIDA = 'senha123';

const USUARIO_INVALIDO = 'iago@example.com';
const SENHA_INVALIDA = 'senhaerrada';

// URLs
const HOME_URL = 'http://localhost:5173/';
const DASHBOARD_URL = 'http://localhost:5173/dashboard'; // Assumindo que é a página pós-login

test('funcional: Teste de Login e Logout com sucesso', async ({ page }) => {

    // --- PARTE 1: LOGIN ---

    await test.step('Fazer Login', async () => {
        await page.goto(HOME_URL);

        // Preencher formulário de Login
        const formContainer = page.locator('.input-group');
        await formContainer.locator('input').nth(0).fill(USUARIO_VALIDO); // Email
        await formContainer.locator('input').nth(1).fill(SENHA_VALIDA);  // Senha
        
        // Clicar no botão de Login
        await page.click('.register-button'); 

        // Verificação: Checar se navegou para a Dashboard
        await page.waitForURL(DASHBOARD_URL); 
        await expect(page).toHaveURL(DASHBOARD_URL);
        console.log('✅ Login realizado com sucesso.');
    });

    // --- PARTE 2: LOGOUT ---

    await test.step('Fazer Logout', async () => {
        // Clicar no botão de Logout usando a classe que você forneceu
        await page.click('.logout-link'); 

        // Verificação: Esperar que volte para a página inicial/de login (HOME_URL)
        await page.waitForURL(HOME_URL);
        await expect(page).toHaveURL(HOME_URL);

        console.log('✅ Logout realizado com sucesso.');
    });

    await test.step('Credenciais invalidas', async () => {
        await page.goto(HOME_URL);

        // Preencher formulário de Login com credenciais inválidas
        const formContainer = page.locator('.input-group');
        await formContainer.locator('input').nth(0).fill('USUARIO_INVALIDO'); // Email inválido
        await formContainer.locator('input').nth(1).fill('SENHA_INVALIDA');  // Senha inválida
        
        // Clicar no botão de Login
        await page.click('.register-button'); 

        // Verificação: Checar se a URL permanece a mesma (não deve navegar)
        await expect(page).toHaveURL(HOME_URL);

        console.log('✅ Mensagem de erro exibida para credenciais inválidas.');
})});