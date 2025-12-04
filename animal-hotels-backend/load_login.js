import http from 'k6/http';
import { check, sleep } from 'k6';

export const options = {
  vus: 500,
  duration: '30s',

  thresholds: {
    // 99% das requisições devem ter sucesso (Status 2xx)
    http_req_failed: ['rate<0.01'], 
    // 90% das requisições devem ter um tempo de resposta (p90) abaixo de 300 milissegundos
    http_req_duration: ['p(90) < 300'], 
    // O sistema não deve falhar mais do que 1% das vezes
    checks: ['rate>0.99'], 
  },
};

// 2. VARIÁVEIS DA REQUISIÇÃO (Ajustadas para sua API)
const LOGIN_URL = 'http://localhost:8000/api/login'; 

// JSON com as credenciais válidas para o teste
const PAYLOAD = JSON.stringify({
    email: 'joao@example.com', 
    password: 'senha123',
});

const PARAMS = {
    headers: {
        'Content-Type': 'application/json',
    },
};

export default function () {
  // Realiza a chamada HTTP POST para o endpoint de login
  const res = http.post(LOGIN_URL, PAYLOAD, PARAMS);

  // Verifica se a resposta foi a esperada (Status 200 ou 201)
  check(res, {
    'status is 200 or 201': (r) => r.status === 200 || r.status === 201, 
    // Verifica se o tempo de resposta é aceitável (abaixo de 500ms)
    'response time is under 500ms': (r) => r.timings.duration < 500,
  });

  // Pausa de 1 segundo para simular o "tempo de pensar" do usuário
  sleep(1); 
}