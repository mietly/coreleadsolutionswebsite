/* Corelead site.js – Menue und Inhaltsverzeichnis, fuer alle Seiten */
(function(){
  var hd=document.getElementById('hd'),bg=document.getElementById('bg');
  if(hd&&bg){
    bg.addEventListener('click',function(){var o=hd.classList.toggle('open');bg.setAttribute('aria-expanded',o);bg.setAttribute('aria-label',o?'Menü schließen':'Menü öffnen');});
    hd.querySelectorAll('nav a').forEach(function(a){a.addEventListener('click',function(){hd.classList.remove('open');bg.setAttribute('aria-expanded','false');bg.setAttribute('aria-label','Menü öffnen');});});
  }
  var links=[].slice.call(document.querySelectorAll('.toc a,.legal-toc a'));
  if(links.length&&'IntersectionObserver' in window){
    var io=new IntersectionObserver(function(es){es.forEach(function(e){if(e.isIntersecting){links.forEach(function(l){l.classList.toggle('on',l.getAttribute('href')==='#'+e.target.id);});}});},{rootMargin:'-40% 0px -55% 0px'});
    links.forEach(function(a){var h=a.getAttribute('href');if(h&&h.charAt(0)==='#'){var s=document.getElementById(h.slice(1));if(s)io.observe(s);}});
  }
})();
