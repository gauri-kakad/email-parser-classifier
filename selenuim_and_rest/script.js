const BASE_URL = "https://jsonplaceholder.typicode.com/posts";

async function sendRequest() {

    const method = document.getElementById("method").value;
    const id = document.getElementById("postId").value;
    const title = document.getElementById("title").value;
    const body = document.getElementById("body").value;

    let url = BASE_URL;
    let options = {
        method: method,
        headers: {
            "Content-Type": "application/json"
        }
    };

    if (method === "GET") {

        url = `${BASE_URL}/${id}`;

    }

    else if (method === "POST") {

        url = BASE_URL;

        options.body = JSON.stringify({
            title: title,
            body: body,
            userId: 1
        });

    }

    else if (method === "PUT") {

        url = `${BASE_URL}/${id}`;

        options.body = JSON.stringify({
            id: id,
            title: title,
            body: body,
            userId: 1
        });

    }

    else if (method === "PATCH") {

        url = `${BASE_URL}/${id}`;

        options.body = JSON.stringify({
            title: title,
            body: body
        });

    }

    else if (method === "DELETE") {

        url = `${BASE_URL}/${id}`;

    }

    try {

        const response = await fetch(url, options);

        let result;

        if (method === "DELETE") {

            result = {
                message: "Delete request completed.",
                status: response.status
            };

        } else {

            result = await response.json();

        }

        document.getElementById("output").textContent =
            JSON.stringify(result, null, 4);

    }

    catch(error){

        document.getElementById("output").textContent = error;

    }

}