function remove_frm_inperr() {
    try {
        remove_frm_err(this.getAttribute('id') + '-err');
    } catch (e) { };
};

function add_frm_inp_evntltnr(inp, func) {
    if (typeof (inp) === 'string') {
        inp = document.getElementById(inp);
    };
    if (inp.getAttribute('data-input-event') != 'true') {
        inp.addEventListener('input', remove_frm_inperr);
        inp.addEventListener('focusout', func);
        inp.setAttribute('data-input-event', 'true');
    };
};

function set_frm_err(err_elem_id, msg) {
    document.getElementById(err_elem_id).innerText = msg;
    document.getElementById(err_elem_id).classList.remove('d-none');
};

function remove_frm_err(err_elem_id) {
    document.getElementById(err_elem_id).classList.add('d-none');
    document.getElementById(err_elem_id).innerHTML = '';
};