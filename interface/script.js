const abrirModal = document.getElementById("abrirModal");
const fechaModal = document.getElementById("fecharModal");
const modalCadastro = document.getElementById("modalCadastro");

abrirModal.addEventListener("click", () => {
    modalCadastro.classList.add("ativo");
});

fechaModal.addEventListener("click", () => {
    modalCadastro.classList.remove("ativo");
});

modalCadastro.addEventListener("click", (event) => {
    if (event.target === modalCadastro) {
        modalCadastro.classList.remove("ativo");
    }
});