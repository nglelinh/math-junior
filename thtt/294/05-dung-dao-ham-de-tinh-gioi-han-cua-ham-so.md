---
layout: thtt_article
title: "Dùng đạo hàm để tính giới hạn của hàm số"
slug: "05-dung-dao-ham-de-tinh-gioi-han-cua-ham-so"
section: "Chuẩn bị thi vào đại học"
author: "Nguyễn Văn Kiên (GV THPT Nguyễn Huệ – Thừa Thiên Huế)"
issue: 294
month: "12"
year: 2001
magazine_pages: "6–7"
pages: "6–7"
lang: vi
permalink: /thtt/294/05-dung-dao-ham-de-tinh-gioi-han-cua-ham-so/
---

Bài toán tính giới hạn của hàm số thường gặp trong các kì thi tuyển sinh Đại học. Học sinh thường sử dụng các phương pháp khử dạng vô định đã học trong chương trình Giải tích lớp 11 như: *Nhóm số hạng làm xuất hiện nhân tử* hoặc *Đổi biến số để đưa về bài toán quen thuộc* hoặc *Dùng phương pháp gọi số hạng vắng* (Xem THTT số 262 (4/1999)) và kết hợp sử dụng các định lí giới hạn về hàm số lượng giác, mũ, lôgarit trong chương trình Giải tích lớp 12.

Ngoài ra, còn một phương pháp khác mà SGK không đề cập đến, đó là dùng định nghĩa đạo hàm để tính giới hạn, phương pháp này dùng được cho một lớp bài toán khá rộng trong chương trình. Xin đưa ra và phân tích một số bài tập minh họa cho phương pháp này.

**Bài toán 1.** Tính giới hạn:
$$L = \lim_{x \to 1} \frac{\sqrt{5 - x} - \sqrt[3]{x^2 + 7}}{x^2 - 1} \qquad (\text{ĐHTC–Kế toán, Hà Nội, 2001}).$$

**Lời giải.** Đặt $f(x) = \sqrt{5 - x} - \sqrt[3]{x^2 + 7} \implies f(1) = 0$.
Tính $f'(x) = \dfrac{-1}{2\sqrt{5 - x}} - \dfrac{2x}{3\sqrt[3]{(x^2 + 7)^2}} \implies f'(1) = -\dfrac{1}{4} - \dfrac{1}{6} = -\dfrac{5}{12}$.
Suy ra:
$$L = \frac{\lim_{x \to 1} \dfrac{f(x) - f(1)}{x - 1}}{\lim_{x \to 1} (x + 1)} = \frac{f'(1)}{2} = \frac{-5}{24}.$$

*Nhận xét.* Nếu dùng phương pháp gọi số hạng vắng để khử dạng vô định, ta đi đến $2$ bài toán mới nhưng lời giải dài dòng:
$$L = \lim_{x \to 1} \frac{\sqrt{5 - x} - 2}{x^2 - 1} + \lim_{x \to 1} \frac{2 - \sqrt[3]{x^2 + 7}}{x^2 - 1}.$$

**Bài toán 2.** Tính giới hạn:
$$L = \lim_{x \to 0} \frac{\sqrt{2x + 1} - \sqrt[3]{x^2 + 1}}{\sin x} \qquad (\text{ĐHQG Hà Nội, 2000}).$$

**Lời giải.** Đặt $f(x) = \sqrt{2x + 1} - \sqrt[3]{x^2 + 1} \implies f(0) = 0$.
Ta viết lại $L = \lim_{x \to 0} \dfrac{\dfrac{f(x) - f(0)}{x - 0}}{\dfrac{\sin x}{x}}$.
Vì $\lim_{x \to 0} \dfrac{\sin x}{x} = 1$, suy ra $L = f'(0)$.
$f'(x) = \dfrac{1}{\sqrt{2x + 1}} - \dfrac{2x}{3\sqrt[3]{(x^2 + 1)^2}} \implies f'(0) = 1$. Vậy $L = 1$.

*Nhận xét.* Nếu sử dụng phương pháp gọi số hạng vắng, ta có bài toán mới khá phức tạp:
$$L = \lim_{x \to 0} \frac{(\sqrt{2x + 1} - 1) + (1 - \sqrt[3]{x^2 + 1})}{x} \cdot \frac{x}{\sin x}.$$

**Bài toán 3.** Tính giới hạn:
$$L = \lim_{x \to 0} \frac{1 - \sqrt{2x + 1} + \sin x}{\sqrt{3x + 4} - 2 - x} \qquad (\text{ĐH GTVT, 1998}).$$

**Lời giải.** Đặt $f(x) = 1 - \sqrt{2x + 1} + \sin x \implies f(0) = 0$ và $f'(0) = 0$.
$g(x) = \sqrt{3x + 4} - 2 - x \implies g(0) = 0$ và $g'(0) = -\dfrac{1}{4}$.
Ta viết lại:
$$L = \lim_{x \to 0} \frac{\dfrac{f(x) - f(0)}{x - 0}}{\dfrac{g(x) - g(0)}{x - 0}} = \frac{f'(0)}{g'(0)} = 0.$$

*Nhận xét.* Nếu sử dụng biểu thức liên hợp ta có cách giải phải biến đổi dài dòng:
$$L = \lim_{x \to 0} \frac{(1 + \sin^2 x + 2\sin x - 2x - 1)(\sqrt{3x + 4} + 2 + x)}{(1 + \sin x + \sqrt{2x + 1})[3x + 4 - (2 + x)^2]}.$$

**Bài toán 4.** Tính giới hạn:
$$L = \lim_{x \to 0} \frac{e^{\sin 2x} - e^{\sin x}}{\sin x} \qquad (\text{ĐH Hàng Hải, Tp. HCM, 1999}).$$

**Lời giải.** Đặt $f(x) = e^{\sin 2x} - e^{\sin x} \implies f(0) = 0$. Ta viết lại:
$$L = \lim_{x \to 0} \frac{\dfrac{e^{\sin 2x} - e^{\sin x}}{x - 0}}{\dfrac{\sin x}{x}}.$$
Vì $\lim_{x \to 0} \dfrac{\sin x}{x} = 1$ suy ra $L = f'(0) = 1$.

*Nhận xét.* Có thể giải cách khác:
$$L = \lim_{x \to 0} \left(2\cos x \frac{e^{\sin 2x} - 1}{\sin 2x} - \frac{e^{\sin x} - 1}{\sin x}\right).$$
Dùng định lí $\lim_{x \to 0} \dfrac{e^x - 1}{x} = 1$ cũng đi đến kết quả $L = 1$.

**Bài toán 5.** Tính $\lim_{x \to \frac{\pi}{4}} \dfrac{\sqrt[3]{\tan x} - 1}{2\sin^2 x - 1}$.

**Lời giải.** Đặt $f(x) = \sqrt[3]{\tan x} - 1 \implies f\left(\dfrac{\pi}{4}\right) = 0$; $g(x) = 2\sin^2 x - 1 \implies g\left(\dfrac{\pi}{4}\right) = 0$.
Suy ra:
$$L = \frac{f'(\pi/4)}{g'(\pi/4)} = \frac{2/3}{2} = \frac{1}{3}.$$

*Nhận xét.* Nếu sử dụng biểu thức liên hợp kết hợp biến đổi lượng giác sẽ dài dòng.

**Bài toán 6.** Tính giới hạn:
$$L = \lim_{x \to 0} \frac{(x^2 + 2001)\sqrt[9]{1 - 5x} - 2001}{x}.$$

**Lời giải.** Đặt $f(x) = (x^2 + 2001)\sqrt[9]{1 - 5x} - 2001$. Lại có $f(0) = 0$.
$$f'(x) = 2x\sqrt[9]{1 - 5x} - \frac{5(2001 + x^2)}{9\sqrt[9]{(1 - 5x)^8}}.$$
Ta có:
$$L = \lim_{x \to 0} \frac{f(x) - f(0)}{x - 0} = f'(0) = \frac{-5(2001)}{9}.$$

*Nhận xét.* Nếu bài toán trên không dùng định nghĩa đạo hàm ta viết lại:
$$L = \lim_{x \to 0} \left[\frac{(x^2 + 2001)(\sqrt[9]{1 - 5x} - 1)}{x} + x\right]. \qquad (1)$$
Ta phải chứng minh bài toán quen thuộc sau đây:
$$\lim_{x \to 0} \left[\frac{\sqrt[n]{1 + ax} - 1}{x}\right] = \frac{a}{n}$$
bằng cách đặt $t = \sqrt[n]{1 + ax}$. Từ đó áp dụng vào (1) để có kết quả. Thật khó khăn phải không các bạn!

## Bài tập tham khảo

Tính các giới hạn sau:
1) $\lim_{x \to a} \dfrac{a^x - x^a}{x - a}$ ($a > 0$)
2) $\lim_{x \to 2} \dfrac{2^x + 2^{3 - x} - 6}{\sqrt{2^{-x}} - 2^{1 - x}}$
3) $\lim_{x \to 0} \dfrac{\sqrt[3]{x^2 + x + 1} - \sqrt[3]{x^3 + 1}}{x}$
4) $\lim_{x \to 0} \dfrac{3^{x^2} - \cos x}{x^2}$ (ĐHSP Hà Nội II – 2000)
5) $\lim_{x \to 0} \dfrac{e^{-2x^2} - \sqrt[3]{1 + x^2}}{\ln(1 + x)}$
6) $\lim_{x \to 0} \dfrac{\sqrt{1 + 2x} - \sqrt[3]{1 + 3x}}{x^2}$ (ĐH Thủy Lợi – 2001)

*LTS: Tòa soạn nhận được bài viết của bạn Nguyễn Văn Thường, đội 5, Thạch Thán, Quốc Oai, Hà Tây có cùng nội dung trên. Xin cảm ơn sự cộng tác của bạn.*
