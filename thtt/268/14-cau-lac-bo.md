---
layout: thtt_article
title: "Câu lạc bộ: Hành trình của con mã — Nghiệm duy nhất? Thật không? — Lời giải đúng rồi ư?"
slug: "14-cau-lac-bo"
section: "Câu lạc bộ"
author: "Ngọc Mai, Kihivi"
issue: 268
month: "10"
year: 1999
magazine_pages: "24"
pages: "24"
lang: vi
permalink: /thtt/268/14-cau-lac-bo/
---

<figure class="thtt-fig">
  <img src="{{ '/public/thtt/268/photos/banner-cau-lac-bo.webp' | relative_url }}" alt="Chuyên mục Câu lạc bộ">
</figure>

## Hành trình của con mã

Một con mã đi theo đường chéo của hình chữ nhật kích thước $2 \times 3$ tới tất cả các ô của bàn cờ, mỗi ô đúng một lần và trở về ô xuất phát ban đầu. Theo hành trình người ta đánh số liên tiếp từ ô số 1 là ô xuất phát đến ô thứ 64 và từ ô này con mã lại trở về ô số 1. Ai đã xóa mất một loạt số ở các ô. Bạn có tìm ra được những con số này không?

<figure class="thtt-fig">
  <img src="{{ '/public/thtt/268/figures/fig-14-ban-co-ma.svg' | relative_url }}" alt="Bàn cờ 8x8 bài toán Hành trình của con mã">
  <figcaption>Bàn cờ $8 \times 8$ với các số đã cho trong hành trình của con mã</figcaption>
</figure>

*NGỌC MAI*

## Nghiệm duy nhất? Thật không?

Rất nhiều bạn đã "bắt mạch" đúng "bệnh". Khi $f'(x) > 0$ với $x \ne 0$ thì $f(x)$ tăng trong từng khoảng: $(-\infty; 0)$; $(0; +\infty)$. Nếu lập bảng biến thiên của $f(x)$, thấy rõ hơn là *phương trình chắc chắn có 2 nghiệm!* Tác giả đã "tưởng" rằng $f(x)$ luôn đồng biến trên một miền!

Nhiều bạn đã đưa ra các bài toán tương tự và chỉ ra lí luận kiểu trên là nhầm.

**Lời giải đúng:** nhờ phép lôgarit hóa phương trình tương đương với ($x \ne 0$):
$$(x - 3)\ln 5 + \frac{x - 3}{x}\ln 2 = 0 \iff (x - 3)\left(\ln 5 + \frac{\ln 2}{x}\right) = 0$$
$$\iff \left[\begin{array}{l} x = 3 \\[4pt] x = -\dfrac{\ln 2}{\ln 5} = -\log_5 2. \end{array}\right.$$

Có bạn chỉ đưa ra lời giải của mình và kết luận lời giải kia dứt khoát là sai! Mong các bạn lưu ý cho là phải chỉ ra *sai lầm ở đâu?*

Các bạn có ý kiến tốt là: Lê Xuân Đại (ĐHKTQD Hà Nội), Vương Minh Quang (PTTH Trần Phú, Hà Nội), Nguyễn Huy Ngọc (ĐHSP Tp Hồ Chí Minh), Nguyễn Thành Trung (PTTH Năng khiếu Hà Tĩnh), Nguyễn Minh Nga (GV THCS Hải Bình, Tĩnh Gia, Thanh Hóa), Thái Tăng Duy (Phan Thiết, Bình Thuận), Phạm Sỹ Nam (cựu SV 36A, khoa Toán, ĐHSP Vinh), Trần Thị Dịu và Nguyễn Khắc Toàn (Hải Phòng).

*KIHIVI*

## Sai lầm ở đâu? — Lời giải đúng rồi ư?

<figure class="thtt-fig">
  <img src="{{ '/public/thtt/268/photos/illus-sai-lam-o-dau.webp' | relative_url }}" alt="Minh họa Sai lầm ở đâu?">
</figure>

Bạn *Phan Sỹ Nam*, cựu sinh viên 36A, Khoa Toán, ĐHSP Vinh có băn khoăn về lời giải bài toán: *Chứng minh rằng nếu $x > 0$ thì với $n \in \mathbb{Z}^+$ ta có:*
$$e^x > 1 + x + \frac{x^2}{2!} + \frac{x^3}{3!} + \dots + \frac{x^n}{n!}$$
trong cuốn *"Toán nâng cao Giải tích 12"*, tác giả N.H.T và N.D.T.

**Lời giải.** Gọi $f_n(x) = e^x - \left(1 + x + \dfrac{x^2}{2!} + \dots + \dfrac{x^n}{n!}\right)$. Ta sẽ chứng minh $f_n(x) > 0$ với $x > 0$.
- $f_1(x) = e^x - 1 > 0$ khi $x > 0$ *(chú ý: theo định nghĩa trên, $f_1(x) = e^x - 1 - x$, chứ không phải $e^x - 1$!)*.
- Giả sử $f_k(x) > 0$ khi $x > 0$, ta chứng minh $f_{k+1}(x) > 0$ khi $x > 0$. Thật vậy: $f'_{k+1}(x) = f_k(x) > 0$ khi $x > 0 \implies f_{k+1}(x)$ đồng biến trong $(0; +\infty)$. Do đó khi $x > 0$ ta có $f_{k+1}(x) > f_{k+1}(0) = 0 \implies$ đpcm.

Lời giải đúng rồi ư? Xin chờ ý kiến của các bạn.

*Nhắn:* Bạn Nam liên lạc gấp với Tòa soạn để cho biết địa chỉ hiện nay. — *KIHIVI*
