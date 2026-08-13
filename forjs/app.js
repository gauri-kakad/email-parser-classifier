const BASE_URL = "https://jsonplaceholder.typicode.com/posts";

// 1. CALLBACK

function getPost(id, callback) {

    fetch(`${BASE_URL}/${id}`)
        .then(response => response.json())
        .then(data => callback(data));
}

console.log("\n========== CALLBACK ==========");

getPost(1, function (data) {
    console.log(data);
});

// 2. CALLBACK HELL

console.log("\n========== CALLBACK HELL ==========");

getPost(1, function (post1) {

    console.log("Post 1");
    console.log(post1);

    getPost(2, function (post2) {

        console.log("Post 2");
        console.log(post2);

        getPost(3, function (post3) {

            console.log("Post 3");
            console.log(post3);

        });

    });

});

// 3. PROMISES

console.log("\n========== PROMISES ==========");

fetch(`${BASE_URL}/4`)
    .then(response => response.json())
    .then(data => {

        console.log(data);

        return fetch(`${BASE_URL}/5`);

    })
    .then(response => response.json())
    .then(data => {

        console.log(data);

    })
    .catch(error => {

        console.log(error);

    });

// 4. ASYNC / AWAIT


async function getPosts() {

    console.log("\n========== ASYNC / AWAIT ==========");

    try {

        const response1 = await fetch(`${BASE_URL}/6`);
        const post1 = await response1.json();

        console.log(post1);

        const response2 = await fetch(`${BASE_URL}/7`);
        const post2 = await response2.json();

        console.log(post2);

    }

    catch (error) {

        console.log(error);

    }

}

getPosts();