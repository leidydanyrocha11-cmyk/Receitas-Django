document.addEventListener('DOMContentLoaded', () => {

    // Evento: botão que mostra (e esconde) o modo de preparo
    const botao = document.querySelector('#botao-preparo');
    const preparo = document.querySelector('#modo-preparo');

    if (botao && preparo) {
        // "Memória de peixinho" do navegador: some quando a página recarrega
        let aberto = false;

        botao.addEventListener('click', () => {
            aberto = !aberto;      // troca: false vira true, true vira false

            if (aberto) {
                preparo.hidden = false;
                botao.textContent = '📕 Esconder modo de preparo';
            } else {
                preparo.hidden = true;
                botao.textContent = '📖 Mostrar modo de preparo';
            }
        });
    }
});
