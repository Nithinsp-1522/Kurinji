/* =====================================================
   KURINJI DANCE TEAM
   MAIN JAVASCRIPT
===================================================== */


/* =====================================================
   MOBILE NAVIGATION
===================================================== */

const menuButton = document.getElementById("menuButton");
const navLinks = document.getElementById("navLinks");


if (menuButton && navLinks) {

    menuButton.addEventListener("click", function () {

        navLinks.classList.toggle("active");

        const isOpen = navLinks.classList.contains("active");

        menuButton.setAttribute(
            "aria-expanded",
            isOpen ? "true" : "false"
        );

        menuButton.setAttribute(
            "aria-label",
            isOpen
                ? "Close navigation menu"
                : "Open navigation menu"
        );

        /*
         * Change hamburger icon
         */

        menuButton.textContent = isOpen ? "×" : "☰";

    });


    /* =================================================
       CLOSE MENU AFTER CLICKING A LINK
    ================================================= */

    const links = navLinks.querySelectorAll("a");

    links.forEach(function (link) {

        link.addEventListener("click", function () {

            navLinks.classList.remove("active");

            menuButton.setAttribute(
                "aria-expanded",
                "false"
            );

            menuButton.setAttribute(
                "aria-label",
                "Open navigation menu"
            );

            menuButton.textContent = "☰";

        });

    });


    /* =================================================
       CLOSE MENU WHEN WINDOW BECOMES DESKTOP SIZE
    ================================================= */

    window.addEventListener("resize", function () {

        if (window.innerWidth > 850) {

            navLinks.classList.remove("active");

            menuButton.setAttribute(
                "aria-expanded",
                "false"
            );

            menuButton.setAttribute(
                "aria-label",
                "Open navigation menu"
            );

            menuButton.textContent = "☰";

        }

    });

}


/* =====================================================
   PLAY BUTTON
===================================================== */

const playButton = document.querySelector(".play-button");


if (playButton) {

    playButton.addEventListener("click", function () {

        /*
         * Video functionality will be connected later.
         * For now, no popup or alert is shown.
         */

        console.log(
            "Kurinji performance video will be connected later."
        );

    });

}