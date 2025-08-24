async function fetchProducts() {
    const res = await fetch('http://localhost:8001/api/products');
    return res.ok ? res.json() : [];
}

function renderProducts(products) {
    const list = document.getElementById('productList');
    list.innerHTML = '';
    if (products.length === 0) {
        list.innerHTML = '<div class="col-12"><p class="text-center">No products found.</p></div>';
        return;
    }
    products.forEach(p => {
        const col = document.createElement('div');
        col.className = 'col-sm-6 col-md-4 col-lg-3';
        col.innerHTML = `
            <div class="card h-100 product-card" style="cursor:pointer;">
                <img src="${p.image}" class="card-img-top p-3" alt="${p.title}" style="height:180px;object-fit:contain;">
                <div class="card-body d-flex flex-column">
                    <h5 class="card-title">${p.title}</h5>
                    <p class="card-text">$${p.price}</p>
                    <p class="card-text text-warning">Rating: ${p.rating?.rate ?? 'N/A'} (${p.rating?.count ?? 0} reviews)</p>
                </div>
            </div>
        `;
        col.querySelector('.product-card').onclick = () => {
            window.location.href = `detail.html?id=${p.id}`;
        };
        list.appendChild(col);
    });
}

document.addEventListener('DOMContentLoaded', () => {
    fetchProducts().then(renderProducts);
});
