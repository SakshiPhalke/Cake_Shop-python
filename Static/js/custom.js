
// ================= CURRENT YEAR (SAFE) =================
function getYear() {
    var yearEl = document.querySelector("#displayYear");
    if (yearEl) {
        yearEl.innerHTML = new Date().getFullYear();
    }
}
getYear();


// ================= ISOTOPE =================
$(window).on('load', function () {

    var $grid = $(".grid").isotope({
        itemSelector: ".all",
        percentPosition: false,
        masonry: {
            columnWidth: ".all"
        }
    });

    $('.filters_menu li').click(function () {
        $('.filters_menu li').removeClass('active');
        $(this).addClass('active');

        var data = $(this).attr('data-filter');
        $grid.isotope({
            filter: data
        });
    });
});


// ================= NICE SELECT =================
$(document).ready(function () {
    $('select').niceSelect();
});


// ================= GOOGLE MAP =================
function myMap() {
    var mapEl = document.getElementById("googleMap");
    if (!mapEl) return;

    var mapProp = {
        center: new google.maps.LatLng(40.712775, -74.005973),
        zoom: 18,
    };

    new google.maps.Map(mapEl, mapProp);
}


// ================= OWL CAROUSEL =================
$(".client_owl-carousel").owlCarousel({
    loop: true,
    margin: 0,
    dots: false,
    nav: true,
    autoplay: true,
    autoplayHoverPause: true,
    navText: [
        '<i class="fa fa-angle-left"></i>',
        '<i class="fa fa-angle-right"></i>'
    ],
    responsive: {
        0: { items: 1 },
        768: { items: 2 },
        1000: { items: 2 }
    }
});


// ================= ADD TO CART (IMPORTANT) =================
document.addEventListener("DOMContentLoaded", function () {

    console.log("custom.js loaded");

    function getCookie(name) {
        let cookieValue = null;
        if (document.cookie && document.cookie !== '') {
            document.cookie.split(';').forEach(cookie => {
                cookie = cookie.trim();
                if (cookie.startsWith(name + '=')) {
                    cookieValue = decodeURIComponent(cookie.substring(name.length + 1));
                }
            });
        }
        return cookieValue;
    }

    const csrftoken = getCookie('csrftoken');

    document.querySelectorAll('.add-to-cart').forEach(btn => {
        btn.addEventListener('click', function () {

            console.log("Add to Cart clicked");

            const cakeID = this.getAttribute('data-cake-id');
            console.log("Cake ID =", cakeID);

            fetch(`/add-to-cart/${cakeID}/`, {
                method: 'POST',
                headers: {
                    'X-CSRFToken': csrftoken
                }
            })
            .then(res => res.json())
            .then(data => {
                alert(data.message);
                window.location.href = "/cart/";
            })
            .catch(err => console.error(err));
        });
    });

});
