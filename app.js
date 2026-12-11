const loginView = document.getElementById("login-view");
const painelView = document.getElementById("painel-view");
const loginForm = document.getElementById("login-form");
const erroMsg = document.getElementById("erro-msg");
const btnEntrar = document.getElementById("btn-entrar");
const btnSair = document.getElementById("btn-sair");

const funcNome = document.getElementById("func-nome");
const funcMeta = document.getElementById("func-meta");
const funcRegistro = document.getElementById("func-registro");
const funcSetor = document.getElementById("func-setor");

function mostrarErro(texto) {
  erroMsg.textContent = texto;
  erroMsg.hidden = false;
}

function esconderErro() {
  erroMsg.textContent = "";
  erroMsg.hidden = true;
}

function abrirPainel(funcionario) {
  funcNome.textContent = funcionario.nome;
  funcMeta.textContent = `Cargo: ${funcionario.cargo}`;
  funcRegistro.textContent = funcionario.registro;
  funcSetor.textContent = funcionario.setor;

  loginView.hidden = true;
  painelView.hidden = false;
}

function bloquearPainel() {
  funcNome.textContent = "";
  funcMeta.textContent = "";
  funcRegistro.textContent = "";
  funcSetor.textContent = "";

  painelView.hidden = true;
  loginView.hidden = false;
  loginForm.reset();
  esconderErro();
}

loginForm.addEventListener("submit", async (event) => {
  event.preventDefault();
  esconderErro();

  const registro = document.getElementById("registro").value.trim();
  const dataNascimento = document.getElementById("data_nascimento").value.trim();

  if (!registro || !dataNascimento) {
    mostrarErro("Preencha o registro e a data de nascimento.");
    return;
  }

  btnEntrar.disabled = true;
  btnEntrar.textContent = "Validando...";

  try {
    const response = await fetch("/api/login", {
      method: "POST",
      headers: { "Content-Type": "application/json" },
      body: JSON.stringify({
        registro,
        data_nascimento: dataNascimento
      })
    });

    const data = await response.json();

    if (!response.ok || !data.ok) {
      bloquearPainel();
      mostrarErro(data.mensagem || "Credenciais inválidas.");
      return;
    }

    abrirPainel(data.funcionario);
  } catch (error) {
    bloquearPainel();
    mostrarErro("Erro ao conectar com o servidor.");
  } finally {
    btnEntrar.disabled = false;
    btnEntrar.textContent = "Validar e Entrar";
  }
});

btnSair.addEventListener("click", bloquearPainel);