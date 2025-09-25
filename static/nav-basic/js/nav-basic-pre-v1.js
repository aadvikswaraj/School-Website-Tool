function toggle_mobile_menu() {
    if (document.querySelector('.sidenav-cnt').classList.contains('d-none')) {
        var elems = document.querySelectorAll('.sidenav>.menu.active');
        for (let i = 0; i < elems.length; i++) {
            remove_class(elems[i], 'active');
        };
        remove_class(document.querySelector('.sidenav-cnt'), 'd-none');
        setTimeout(() => {
            add_class(document.querySelector('.sidenav'), 'active');
        }, 0);
    }
    else{
        remove_class(document.querySelector('.sidenav'), 'active');
        setTimeout(() => {
            add_class(document.querySelector('.sidenav-cnt'), 'd-none');
        }, 200);
    };
};

function toggle_micromenu(elem) {
    elem.parentElement.classList.toggle('active');
};