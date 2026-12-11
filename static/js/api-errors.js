/* Exibe mensagens de erro devolvidas pela API nas chamadas AJAX. */
(function ($) {
    "use strict";

    $(document).ajaxError(function (event, xhr) {
        var mensagem = null;

        if (xhr.responseJSON) {
            mensagem = xhr.responseJSON.erro || xhr.responseJSON.mensagem;
        }

        if (!mensagem && xhr.responseText) {
            try {
                var payload = JSON.parse(xhr.responseText);
                mensagem = payload.erro || payload.mensagem;
            } catch (e) {
                mensagem = null;
            }
        }

        if (mensagem) {
            window.alert(mensagem);
            return;
        }

        if (xhr.status === 400) {
            window.alert('Requisição inválida. Verifique os dados e tente novamente.');
        }
    });
})(jQuery);
