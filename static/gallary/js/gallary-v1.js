var pswpElement = document.querySelector('.pswp');
function open_photos_model(index) {
    var options = {
        index: index
    };
    var gallary = new PhotoSwipe(pswpElement, PhotoSwipeUI_Default, photos, options);
    gallary.init();
};

function open_vd_model(src) {
    add_class(document.querySelector('body'), 'o-hidden');
    remove_class(document.querySelector('.vd-model'), 'd-none');
    document.querySelector('.vd-model video').src = src;
};

function close_vd_model() {
    remove_class(document.querySelector('body'), 'o-hidden');
    add_class(document.querySelector('.vd-model'), 'd-none');
    document.querySelector('.vd-model video').src = '';
};