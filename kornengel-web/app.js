var currentLang = 'th';

var uiText = {
  th: {
    title: 'KORNENGEL OS v1.5',
    sub: 'คำถามที่พบบ่อย (FAQ)',
    search: 'ค้นหาคำถาม...',
    qa: 'ดู Q&A ทั้งหมด',
    ask: 'ถามคำถามใหม่',
    bug: 'รายงานบั๊ก (Report Bug)',
    release: 'ดาวน์โหลด APK v1.5',
    back: 'เปลี่ยนภาษา',
    footer: 'Kornengel OS v1.5 • FAQ'
  },
  en: {
    title: 'KORNENGEL OS v1.5',
    sub: 'Frequently Asked Questions (FAQ)',
    search: 'Search questions...',
    qa: 'View all Q&A',
    ask: 'Ask a new question',
    bug: 'Report Bug',
    release: 'Download APK v1.5',
    back: 'Change language',
    footer: 'Kornengel OS v1.5 • FAQ'
  }
};

var faqData = {
  th: [
    { q: 'Kornengel OS คืออะไร?', a: 'ระบบจำลองและชุดแอป/เกมที่พัฒนาบน Android โดยใช้ WebView และเครื่องมือใน Termux' },
    { q: 'เวอร์ชัน 1.0 กับ 1.5 ต่างกันอย่างไร?', a: '1.0 เป็นรุ่นทางการแรก ส่วน 1.5 ทางการเป็นรุ่นล่าสุดที่มีปุ่ม Report Bug, ปุ่ม Q&A และไอคอนน้องฮูก' },
    { q: 'ติดตั้ง APK แล้วไอคอนไม่เปลี่ยนทำอย่างไร?', a: 'ให้ถอนแอป Kornengel OS ตัวเก่าออกก่อนติดตั้งตัวใหม่ หรือรีสตาร์ท launcher/เครื่องหนึ่งครั้ง' },
    { q: 'ปุ่ม Report Bug และ Q&A ทำงานอย่างไร?', a: 'Report Bug เปิด GitHub Issues พร้อมเทมเพลตแจ้งบั๊ก ส่วน Q&A เปิดหน้ารวมคำถามที่กรองด้วย label question' },
    { q: 'ต้องใช้อินเทอร์เน็ตไหม?', a: 'เกมและเครื่องมือส่วนใหญ่ใช้งานออฟไลน์ได้ ยกเว้นฟีเจอร์ที่เปิดลิงก์หรืออัปเดตผ่าน GitHub' },
    { q: 'รองรับ Android เวอร์ชันไหน?', a: 'ออกแบบให้ใช้งานได้ตั้งแต่ Android 6.0 ขึ้นไป และทดสอบหลักบน Samsung Galaxy J7 (2015)' },
    { q: 'เปิด GitHub บน J7 แล้วขึ้น Error 500 ทำอย่างไร?', a: 'หน้าเว็บ GitHub อาจหนักเกินไปสำหรับ J7 ให้ใช้ GitHub App หรือเปิด URL ตรงอย่าง /tree/main/osapp หรือ /releases แทน' },
    { q: 'ข้อมูลส่วนตัวปลอดภัยไหม?', a: 'ไม่มีการเก็บข้อมูลผู้ใช้ ไม่ฝัง Token ในแอป และไฟล์คีย์/ไฟล์ build ถูกกันออกจาก Git' },
    { q: 'ดาวน์โหลดเวอร์ชันล่าสุดได้จากไหน?', a: 'กดปุ่มดาวน์โหลด APK v1.5 ด้านบน หรือเข้าหน้า Releases ของ repo termux-linux' }
  ],
  en: [
    { q: 'What is Kornengel OS?', a: 'A simulated OS and app/game suite built for Android using WebView and Termux tools.' },
    { q: 'What is the difference between 1.0 and 1.5?', a: '1.0 is the first official release; 1.5 official adds Report Bug, Q&A buttons, and the Nong Hook icon.' },
    { q: 'App icon did not change after installing APK. What to do?', a: 'Uninstall the old Kornengel OS first, then install the new APK, or restart the launcher/device once.' },
    { q: 'How do Report Bug and Q&A work?', a: 'Report Bug opens GitHub Issues with the bug template; Q&A opens issues filtered by the question label.' },
    { q: 'Does it need internet?', a: 'Most games and tools work offline; only link-opening and GitHub update features need internet.' },
    { q: 'Which Android versions are supported?', a: 'Designed for Android 6.0 and above, primarily tested on Samsung Galaxy J7 (2015).' },
    { q: 'GitHub shows Error 500 on J7 sometimes. What to do?', a: 'The full GitHub page may be heavy for J7; use the GitHub App or direct URLs like /tree/main/osapp or /releases.' },
    { q: 'Is privacy safe?', a: 'No user data is collected, no token is embedded in the app, and keystore/build files are excluded from Git.' },
    { q: 'Where can I download the latest version?', a: 'Tap the Download APK v1.5 button above, or visit the Releases page of the termux-linux repo.' }
  ]
};

function setLang(lang) {
  currentLang = lang;
  document.getElementById('screen-lang').classList.add('hidden');
  document.getElementById('screen-main').classList.remove('hidden');

  var t = uiText[lang];
  document.getElementById('page-title').innerText = t.title;
  document.getElementById('page-sub').innerText = t.sub;
  document.getElementById('search-box').placeholder = t.search;
  document.getElementById('btn-qa').innerText = t.qa;
  document.getElementById('btn-ask').innerText = t.ask;
  document.getElementById('btn-bug').innerText = t.bug;
  document.getElementById('btn-release').innerText = t.release;
  document.getElementById('btn-back').innerText = t.back;
  document.getElementById('footer-text').innerText = t.footer;
  document.getElementById('search-box').value = '';
  filterFaq();
}

function backLang() {
  document.getElementById('screen-main').classList.add('hidden');
  document.getElementById('screen-lang').classList.remove('hidden');
}

function filterFaq() {
  var keyword = document.getElementById('search-box').value.toLowerCase();
  var list = document.getElementById('faq-list');
  list.innerHTML = '';

  faqData[currentLang].forEach(function(item) {
    if (item.q.toLowerCase().indexOf(keyword) !== -1 || item.a.toLowerCase().indexOf(keyword) !== -1) {
      var details = document.createElement('details');
      var summary = document.createElement('summary');
      summary.textContent = item.q;
      var ans = document.createElement('div');
      ans.className = 'answer';
      ans.textContent = item.a;
      details.appendChild(summary);
      details.appendChild(ans);
      list.appendChild(details);
    }
  });
}

function openUrl(url) {
  if (typeof Android !== 'undefined' && Android.openUrl) {
    Android.openUrl(url);
  } else {
    window.open(url, '_blank');
  }
}
