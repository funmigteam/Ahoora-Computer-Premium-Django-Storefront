document.addEventListener('DOMContentLoaded', function () {

    window.addEventListener('load', function () {
        var loader = document.getElementById('page-loader');
        if (loader) {
            setTimeout(function () { loader.classList.add('loaded'); }, 500);
        }
    });

    var header = document.getElementById('siteHeader');
    function handleHeaderScroll() {
        if (window.scrollY > 40) header.classList.add('scrolled');
        else header.classList.remove('scrolled');
    }
    if (header) {
        window.addEventListener('scroll', handleHeaderScroll, { passive: true });
        handleHeaderScroll();
    }

    var navToggle = document.getElementById('navToggle');
    var mainNav = document.getElementById('mainNav');
    if (navToggle && mainNav) {
        navToggle.addEventListener('click', function (e) {
            e.stopPropagation();
            mainNav.classList.toggle('open');
            document.body.classList.toggle('nav-open', mainNav.classList.contains('open'));
        });
        mainNav.querySelectorAll('a').forEach(function (link) {
            link.addEventListener('click', function () {
                mainNav.classList.remove('open');
                document.body.classList.remove('nav-open');
            });
        });
        document.addEventListener('click', function (e) {
            if (mainNav.classList.contains('open') &&
                !mainNav.contains(e.target) &&
                !navToggle.contains(e.target)) {
                mainNav.classList.remove('open');
                document.body.classList.remove('nav-open');
            }
        });
    }

    var typeEl = document.getElementById('typewriter');
    if (typeEl) {
        var words = (typeEl.dataset.words || '').split(',').filter(Boolean);
        var wIndex = 0, chIndex = 0, deleting = false;

        function typeLoop() {
            if (!words.length) return;
            var current = words[wIndex];
            if (!deleting) {
                chIndex++;
                typeEl.textContent = current.slice(0, chIndex);
                if (chIndex === current.length) {
                    deleting = true;
                    setTimeout(typeLoop, 1400);
                    return;
                }
            } else {
                chIndex--;
                typeEl.textContent = current.slice(0, chIndex);
                if (chIndex === 0) {
                    deleting = false;
                    wIndex = (wIndex + 1) % words.length;
                }
            }
            setTimeout(typeLoop, deleting ? 45 : 90);
        }
        typeLoop();
    }

    var revealEls = document.querySelectorAll('.reveal-up');
    if ('IntersectionObserver' in window && revealEls.length) {
        var revealObserver = new IntersectionObserver(function (entries) {
            entries.forEach(function (entry) {
                if (entry.isIntersecting) {
                    entry.target.classList.add('in-view');
                    revealObserver.unobserve(entry.target);
                }
            });
        }, { threshold: 0.15 });
        revealEls.forEach(function (el) { revealObserver.observe(el); });
    } else {
        revealEls.forEach(function (el) { el.classList.add('in-view'); });
    }

    var counters = document.querySelectorAll('.stat-number');
    function animateCounter(el) {
        var target = parseInt(el.dataset.target, 10) || 0;
        var duration = 1600;
        var startTime = null;

        function step(timestamp) {
            if (!startTime) startTime = timestamp;
            var progress = Math.min((timestamp - startTime) / duration, 1);
            var eased = 1 - Math.pow(1 - progress, 3);
            el.textContent = Math.floor(eased * target).toLocaleString('fa-IR');
            if (progress < 1) requestAnimationFrame(step);
            else el.textContent = target.toLocaleString('fa-IR');
        }
        requestAnimationFrame(step);
    }
    if ('IntersectionObserver' in window && counters.length) {
        var counterObserver = new IntersectionObserver(function (entries) {
            entries.forEach(function (entry) {
                if (entry.isIntersecting) {
                    animateCounter(entry.target);
                    counterObserver.unobserve(entry.target);
                }
            });
        }, { threshold: 0.5 });
        counters.forEach(function (el) { counterObserver.observe(el); });
    }

    var tiltCards = document.querySelectorAll('.tilt-card');
    tiltCards.forEach(function (card) {
        card.addEventListener('mousemove', function (e) {
            var rect = card.getBoundingClientRect();
            var x = e.clientX - rect.left;
            var y = e.clientY - rect.top;
            var centerX = rect.width / 2;
            var centerY = rect.height / 2;
            var rotateX = ((y - centerY) / centerY) * -6;
            var rotateY = ((x - centerX) / centerX) * 6;
            card.style.transform = 'perspective(700px) rotateX(' + rotateX + 'deg) rotateY(' + rotateY + 'deg) translateY(-4px)';
        });
        card.addEventListener('mouseleave', function () {
            card.style.transform = 'perspective(700px) rotateX(0) rotateY(0) translateY(0)';
        });
    });

    var canvas = document.getElementById('bg-canvas');
    if (canvas && canvas.getContext) {
        var ctx = canvas.getContext('2d');
        var particles = [];
        var particleCount = window.innerWidth < 700 ? 45 : 90;
        var mouse = { x: null, y: null };

        function resizeCanvas() {
            canvas.width = window.innerWidth;
            canvas.height = window.innerHeight;
        }
        resizeCanvas();
        window.addEventListener('resize', resizeCanvas);

        function Particle() {
            this.x = Math.random() * canvas.width;
            this.y = Math.random() * canvas.height;
            this.vx = (Math.random() - 0.5) * 0.4;
            this.vy = (Math.random() - 0.5) * 0.4;
            this.radius = Math.random() * 1.6 + 0.6;
        }

        for (var i = 0; i < particleCount; i++) particles.push(new Particle());

        window.addEventListener('mousemove', function (e) {
            mouse.x = e.clientX;
            mouse.y = e.clientY;
        });

        function drawParticles() {
            ctx.clearRect(0, 0, canvas.width, canvas.height);
            for (var a = 0; a < particles.length; a++) {
                var p = particles[a];
                p.x += p.vx;
                p.y += p.vy;
                if (p.x < 0 || p.x > canvas.width) p.vx *= -1;
                if (p.y < 0 || p.y > canvas.height) p.vy *= -1;

                ctx.beginPath();
                ctx.arc(p.x, p.y, p.radius, 0, Math.PI * 2);
                ctx.fillStyle = 'rgba(0, 229, 199, 0.55)';
                ctx.fill();

                for (var b = a + 1; b < particles.length; b++) {
                    var q = particles[b];
                    var dx = p.x - q.x, dy = p.y - q.y;
                    var dist = Math.sqrt(dx * dx + dy * dy);
                    if (dist < 130) {
                        ctx.beginPath();
                        ctx.moveTo(p.x, p.y);
                        ctx.lineTo(q.x, q.y);
                        ctx.strokeStyle = 'rgba(108, 92, 231,' + (1 - dist / 130) * 0.25 + ')';
                        ctx.lineWidth = 1;
                        ctx.stroke();
                    }
                }
            }
            requestAnimationFrame(drawParticles);
        }
        drawParticles();
    }
});
