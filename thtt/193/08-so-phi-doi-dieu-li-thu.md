---
layout: thtt_article
title: "Số φ — Đôi điều lí thú"
slug: "08-so-phi-doi-dieu-li-thu"
section: "Tìm hiểu thêm về toán học"
author: "Nguyễn Cang"
issue: 193
month: "7"
year: 1993
magazine_pages: "7"
pages: "7"
lang: vi
permalink: /thtt/193/08-so-phi-doi-dieu-li-thu/
---

Ta hãy xét một dãy các số nguyên được thành lập theo quy tắc sau:

$$u_{n - 1} + u_n = u_{n + 1}.$$

Ví dụ: $1, 3, 4, 7, 11, 18, \dots$ với $u_1 = 1,\; u_2 = 3$, v.v...

Dãy như trên có tên là *dãy Lucas*.

Ta lập tỷ số giữa $2$ số hạng $u_{33}$ và $u_{32}$:

$$\frac{u_{33}}{u_{32}} = \frac{5781196}{3570847}. \qquad (\alpha)$$

Ta lập một dãy khác cũng theo quy tắc trên:

$$-3,\; +4,\; 1,\; 5,\; 6,\; 11,\; 17,\; 28,\; 45,\; \dots$$

và lập tỷ số:

$$\frac{u_{25}}{u_{24}} = \frac{160996}{99501}. \qquad (\beta)$$

Tỷ số $(\alpha)$ là $1{,}618\dots$ Tỷ số $(\beta)$ cũng cho kết quả $1{,}618\dots$ Nếu $n$ đủ lớn thì $\dfrac{u_{n + 1}}{u_n} = 1{,}618\dots$ và người ta nhận thấy rằng $n$ càng tăng thì tỷ số $u_{n + 1}/u_n$ càng gần nghiệm dương của phương trình bậc hai $x^2 - x - 1 = 0$. Nghiệm dương này được mang tên là $\varphi$. Các nhà toán học gọi $\varphi$ là *«số vàng»* vì có không biết bao nhiêu là tính chất kì lạ của nó!

$$\lim_{n \to \infty} \frac{u_{n + 1}}{u_n} = \varphi.$$

Bây giờ nếu ta chọn những số nguyên âm làm $2$ số hạng đầu tiên của dãy Lucas. Ví dụ: $u_1 = -1,\; u_2 = -5, \dots$ và ta thấy $u_{11}/u_{12} = 0{,}618 \approx \dfrac{1}{\varphi}$ và $\lim \dfrac{u_n}{u_{n + 1}} = -\varphi'$ (tức $\dfrac{1}{\varphi}$).

Các nhà khoa học tự hỏi: Phải chăng đây là một trong những «hằng số của thiên nhiên»? Đặt vấn đề như vậy không có gì là quá đáng khi ở vật lý lý thuyết, vật lý hạt nhân cũng có những hằng số như vậy. Ví dụ ta gặp hằng số $c$ trong tốc độ truyền sóng điện từ (ví dụ ánh sáng) trong chân không hay hằng số $h$ gọi là hằng số Plăng (Planck) trong nghiên cứu nguyên tử, hạt nhân và bức xạ của nó. Quen thuộc nhất đối với người làm toán là lấy số $e$ làm cơ sở cho lôga Népen. Và điều lý thú là các hằng số như $e$, $i$ (bằng $\sqrt{-1}$), $\pi$ lại liên kết với nhau trong một biểu thức đẹp: $e^{i\pi} = -1$.

Trở lại phương trình $x^2 - x - 1 = 0$. Ta có hai nghiệm của nó có đặc điểm lý thú:

$$\varphi \text{ (nghiệm dương)} \approx 1{,}61803, \qquad \varphi' \text{ (nghiệm âm)} \approx -0{,}61803,$$

$$\varphi + \varphi' = 1; \qquad \varphi\varphi' = -1; \qquad \varphi^2 = \varphi + 1 \approx 2{,}61803$$

và trong lượng giác ta có bảng sau đây:

| Góc (rad) | Góc (độ) | $(2\sin)^2$ | $(2\cos)^2$ |
| :--- | :--- | :--- | :--- |
| $\pi/20$ | $9^\circ$ | $2 - \sqrt{\varphi + 2}$ | $2 + \sqrt{\varphi + 2}$ |
| $\pi/10$ | $18^\circ$ | $\varphi' + 1$ | $\varphi + 2$ |
| $3\pi/20$ | $27^\circ$ | $2 - \sqrt{\varphi' + 2}$ | $2 + \sqrt{\varphi' + 2}$ |
| $\pi/5$ | $36^\circ$ | $\varphi' + 2$ | $\varphi + 1$ |
| $\pi/4$ | $45^\circ$ | $\varphi + \varphi'$ | $\varphi + \varphi'$ |
| $9\pi/20$ | $81^\circ$ | $2 + \sqrt{\varphi + 2}$ | $2 - \sqrt{\varphi + 2}$ |

Chúng tôi xin có dịp giới thiệu thêm nhiều điều kì lạ nữa về số $\varphi$ đã được H.E. Huntley đề cập đến.

<figure class="thtt-fig">
  <img src="{{ '/public/thtt/193/photos/so-phi-thuyen.webp' | relative_url }}" alt="Tranh khắc minh họa cuối bài Số phi">
</figure>
