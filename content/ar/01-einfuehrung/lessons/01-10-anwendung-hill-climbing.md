في الصفحة السابقة تعرفنا على خوارزمية *تسلق التل بالانحدار الأشد (steepest descent hill climbing)*. يمكنك هنا تجربتها مباشرةً في المتصفح: يقوم هذا المثال بتصغير الدالة البسيطة `f(x) = x²` بلغة JavaScript.

عدّل الشيفرة — مثلًا مقدار الخطوة ε أو موضع البداية — ثم نفّذها. ولاحظ ما يحدث إذا اختير ε صغيرًا جدًا أو كبيرًا جدًا.

:::runnable{lang="js"}
// تسلق التل (Hill Climbing) (الانحدار الأشد) على f(x) = x^2
function f(x) { return x * x; }

let x = 4.0;                 // موضع البداية
const epsilon = 0.5;         // مقدار الخطوة (الاستدلال)

for (let i = 0; i < 50; i++) {
  const links = x - epsilon;
  const rechts = x + epsilon;
  if (f(links) < f(x) && f(links) <= f(rechts)) {
    x = links;
  } else if (f(rechts) < f(x)) {
    x = rechts;
  } else {
    console.log("الخطوة " + i + ": الحد الأدنى المحلي عند x = " + x.toFixed(6) + "، f(x) = " + f(x).toFixed(6));
    break;
  }
  if (i % 10 === 0) console.log("الخطوة " + i + ": x = " + x.toFixed(6) + "، f(x) = " + f(x).toFixed(6));
}
console.log("النتيجة: x = " + x.toFixed(6) + " مع f(x) = " + f(x).toFixed(6));
:::

:::note{title="ملاحظة"}
مع ε = 0.5 لا تحتاج الطريقة إلا إلى خطوات قليلة. خفّض ε إلى 0.01: ستصبح النتيجة أدق، لكن عدد التكرارات سيرتفع بشكل ملحوظ — وهذا بالضبط التوازن (Trade-off) الوارد في النظرية.
:::