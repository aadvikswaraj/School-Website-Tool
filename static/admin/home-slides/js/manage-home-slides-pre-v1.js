async function delete_home_slide(slide_id, elem) {
    if (window.confirm('Are you sure, you wants to delete this home slide?')){
        elem.disabled = true;
        elem.innerText = 'Please wait...';
        var xhr = await xhr_request('POST', '/api/admin/home-slide/delete/', JSON.stringify({
            'slide_id':slide_id
        }), {'Content-Type':'application/json', 'x-csrftoken':getcookie('csrftoken')});
        if (xhr.success && xhr.status === 200) {
            var resp = JSON.parse(xhr.response);
            if (resp.success) {
                document.querySelector(`tr[data-slide-id="${slide_id}"]`).remove();
                if (!document.querySelector('tr[data-slide-id]')) {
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