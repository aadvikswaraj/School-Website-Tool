function count_chars(string) {
    if (string.toString().length == 0) {
        return 0;
    }
    else {
        var nospace_pattern = new RegExp("\\s+");
        var no_of_characters = 0;
        for (var index = 0; index < string.toString().length; index++) {
            if (!nospace_pattern.test(string.toString()[index])) {
                no_of_characters += 1;
            };
        };
        return no_of_characters;
    };
};

function getcookie(name) {
    const value = `; ${document.cookie}`;
    const parts = value.split(`; ${name}=`);
    if (parts.length === 2) return parts.pop().split(';').shift();
};

function add_remove_class(add_1_remove_0, target, target_class) {
    var elem = document.getElementById(target);
    try {
        var elemclist = elem.getAttribute("class").split(" ");
    } catch (error) {
        var elemclist = [];
    };
    if (add_1_remove_0 == 1) {
        if (!elemclist.includes(target_class)) {
            elem.className += ` ${target_class}`;
        };
    }
    else {
        for (var i = 0; i < elemclist.length; i++) {
            if (elemclist[i] == target_class) {
                elemclist.splice(i, 1);
            };
        };
        elem.className = elemclist.join(" ");
    };
};

function add_remove_class_elem(add_1_remove_0, target_element, target_class) {
    try {
        var elemclist = target_element.getAttribute("class").split(" ");
    } catch (error) {
        var elemclist = [];
    };
    if (add_1_remove_0 == 1) {
        if (!elemclist.includes(target_class)) {
            target_element.className += ` ${target_class}`;
        };
    }
    else {
        for (var i = 0; i < elemclist.length; i++) {
            if (elemclist[i] == target_class) {
                elemclist.splice(i, 1);
            };
        };
        target_element.className = elemclist.join(" ");
    };
};

function add_class(element, yourclass) {
    if (typeof (element) === "string") {
        add_remove_class(1, element, yourclass);
    }
    else {
        add_remove_class_elem(1, element, yourclass);
    };
};

function remove_class(element, yourclass) {
    if (typeof (element) === "string") {
        add_remove_class(0, element, yourclass);
    }
    else {
        add_remove_class_elem(0, element, yourclass);
    };
};

function preventdefault_event(e) {
    e.preventDefault();
};

function generate_formdata(data) {
    var form = new FormData();
    for (var i in data) {
        form.append(i, data[i]);
    };
    return form;
};

function validate_string_length(str, max_length, min_length=1,check_only_num=false) {
    try {
        if (str === null || str === undefined) {
            return "null";
        }
        else {
            str = String(str);
        };
        if (count_chars(str) === 0) {
            if (min_length == 0 || max_length == 0) {
                return {"status":"success"};
            }
            else {
                return {"status":"null"};
            };
        }
        else if (str.length <= max_length && str.length >= min_length) {
            if (check_only_num == true && isNaN(str) == false) {
                return {"status":"n-error"};
            }
            else {
                return {"status":"success"};
            };
        }
        else{
            if (str.length > max_length) {
                return {"status":"l-error"};
            }
            else{
                return {"status":"min-error"};
            };
        };
    }
    catch (e) {
        return {"status":"error"};
    };
};

function isInt(n){
    return Number(n) % 1 === 0;
};

function isFloat(n){
    return Number(n) % 1 !== 0;
};

function xhr_request(method, url, data, headers) {
    return new Promise(function (resolve, reject) {
        var resp = {'success':false};
        var xhr = new XMLHttpRequest();
        xhr.open(method, url, true);
        for (var key in headers) {
            xhr.setRequestHeader(key, headers[key]);
        };
        xhr.onload = function () {
            resp.success = true;
            resp.status = this.status;
            resp.response = this.response;
            resp.response_url = this.responseURL;
            resp.headers = this.getAllResponseHeaders();
            resolve(resp);
        };
        xhr.onerror = function(){
            resolve(resp);
        };
        xhr.send(data);
    });
};