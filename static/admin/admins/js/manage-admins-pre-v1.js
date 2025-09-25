async function delete_admin(admin_id, elem) {
    if (window.confirm('Are you sure, you wants to delete this admin?')){
        elem.disabled = true;
        elem.innerText = 'Please wait...';
        var xhr = await xhr_request('POST', '/api/admin/admin/delete/', JSON.stringify({
            'admin_id':admin_id
        }), {'Content-Type':'application/json', 'x-csrftoken':getcookie('csrftoken')});
        if (xhr.success && xhr.status === 200) {
            var resp = JSON.parse(xhr.response);
            if (resp.success) {
                document.querySelector(`tr[data-admin-id="${admin_id}"]`).remove();
                if (!document.querySelector('tr[data-admin-id]')) {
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

async function logout_all_sessions(admin_id, elem) {
    if (window.confirm('Are you sure, you wants to logout all session?')){
        elem.disabled = true;
        elem.innerText = 'Please wait...';
        var xhr = await xhr_request('POST', '/api/admin/admin/session/logout-all/', JSON.stringify({
            'admin_id':admin_id
        }), {'Content-Type':'application/json', 'x-csrftoken':getcookie('csrftoken')});
        elem.disabled = false;
        elem.innerText = 'Logout All Sessions';
        if (xhr.success && xhr.status === 200) {
            var resp = JSON.parse(xhr.response);
            if (resp.success) {}
            else if (resp.error) {
                window.alert('There was some error. Try again!')
            }
            else {
                window.location.reload();
            };
        }
        else{
            window.alert('There was some error. Try again!');
        };
    };
};