async function delete_static_page(page_id, elem) {
    if (window.confirm('Are you sure, you wants to delete this static page?')){
        elem.disabled = true;
        elem.innerText = 'Please wait...';
        var xhr = await xhr_request('POST', '/api/admin/static-page/delete/', JSON.stringify({
            'page_id':page_id
        }), {'Content-Type':'application/json', 'x-csrftoken':getcookie('csrftoken')});
        if (xhr.success && xhr.status === 200) {
            var resp = JSON.parse(xhr.response);
            if (resp.success) {
                document.querySelector(`tr[data-page-id="${page_id}"]`).remove();
                if (!document.querySelector('tr[data-page-id]')) {
                    window.location.reload();
                };
            }
            else if (resp.error) {
                elem.disabled = false;
                elem.innerText = 'Delete';
                window.alert('There was some error. Try again!')
            }
            else {
                window.location.reload();
            };
        }
        else{
            elem.disabled = false;
            elem.innerText = 'Delete';
            window.alert('There was some error. Try again!');
        };
    };
};

async function get_static_page_views(page_id) {
    var xhr = await xhr_request('POST', '/api/admin/static-page/get-views/', JSON.stringify({
        'page_id':page_id,
        'upto':30,
    }), {'Content-Type':'application/json', 'x-csrftoken':getcookie('csrftoken')});
    var views_field = document.querySelector(`tr[data-page-id="${page_id}"]>td[data-type="views"]`);
    var error_icon = '<svg viewBox="0 0 24 24" width="24" height="24" stroke="currentColor" stroke-width="2" fill="none" stroke-linecap="round" stroke-linejoin="round" class="css-i6dzq1"><path d="M10.29 3.86L1.82 18a2 2 0 0 0 1.71 3h16.94a2 2 0 0 0 1.71-3L13.71 3.86a2 2 0 0 0-3.42 0z"></path><line x1="12" y1="9" x2="12" y2="13"></line><line x1="12" y1="17" x2="12.01" y2="17"></line></svg>';
    if (xhr.success && xhr.status === 200) {
        var resp = JSON.parse(xhr.response);
        if (resp.success) {
            if (resp.data.url) {
                views_field.innerHTML = '<a><a>';
                var a = views_field.querySelector('a');
                a.target = '_blank';
                a.href = resp.data.url;
                a.innerText = resp.data.views;
            }
            else{
                views_field.innerText = resp.data.views;
            };
        }
        else if (resp.error) {
            views_field.innerHTML = error_icon;
        }
        else {
            window.location.reload();
        };
    }
    else{
        views_field.innerHTML = error_icon;
    };
};