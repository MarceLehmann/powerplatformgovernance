/* Message Center: Filter nach Produkt, Bedeutung, Quelle und Frist. Ohne JavaScript bleibt die volle Liste sichtbar. */
(function () {
  var root = document.querySelector('.mc-list-page');
  if (!root) { return; }
  var form = root.querySelector('.mc-filters');
  var rows = Array.prototype.slice.call(root.querySelectorAll('.mc-row'));
  var out = root.querySelector('.mc-count');
  var empty = root.querySelector('.mc-empty');
  form.hidden = false;

  function apply() {
    var product = form.elements.product.value;
    var importance = form.elements.importance.value;
    var source = form.elements.source.value;
    var deadline = form.elements.deadline.checked;
    var shown = 0;
    rows.forEach(function (row) {
      var ok = (!product || (' ' + row.dataset.products + ' ').indexOf(' ' + product + ' ') > -1) &&
               (!importance || row.dataset.importance === importance) &&
               (!source || row.dataset.source === source) &&
               (!deadline || row.dataset.deadline === '1');
      row.hidden = !ok;
      if (ok) { shown += 1; }
    });
    Array.prototype.forEach.call(root.querySelectorAll('ol[data-mc-group]'), function (list) {
      var visible = list.querySelector('.mc-row:not([hidden])');
      list.hidden = !visible;
      var head = list.previousElementSibling;
      if (head && head.hasAttribute('data-mc-group')) { head.hidden = !visible; }
    });
    empty.hidden = shown > 0;
    out.textContent = shown + ' / ' + rows.length;
  }

  form.addEventListener('change', apply);
  form.addEventListener('submit', function (e) { e.preventDefault(); });
  apply();
})();
