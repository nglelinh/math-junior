---
layout: thtt_article
title: "Một bài toán cực trị"
slug: "06-mot-bai-toan-cuc-tri"
section: "Bạn đọc tìm tòi"
author: "Hoàng Ngọc Cảnh – Từ Hữu Sơn (GV trường THPT chuyên Hà Tĩnh)"
issue: 387
month: "09"
year: 2009
magazine_pages: "11–13"
pages: "11–13"
lang: vi
permalink: /thtt/387/06-mot-bai-toan-cuc-tri/
---

Một lần cô bạn đồng nghiệp nhờ chúng tôi giải bài toán sau:

- *Tìm giá trị lớn nhất (GTLN), giá trị nhỏ nhất (GTNN) của các hàm số*

$$y = 3^{|\sin x|} + 3^{|\cos x|}, \qquad y = 4^{|\sin x|} + 4^{|\cos x|}. \qquad (*)$$

Thoạt nhìn, nghĩ bài toán này có lẽ không khó lắm, nhưng tôi đã nhầm, thật không hề dễ chút nào. Tôi đã khá vất vả để tìm ra lời giải trọn vẹn của bài toán. Lời giải khá thú vị, phải dùng một số kĩ thuật về phương pháp hàm số và so sánh các số. Không dừng lại ở đó, chúng tôi đi tìm lời giải cho bài toán tổng quát:

- *Tìm GTLN, GTNN của hàm số*

$$f(x) = a^x + a^{\sqrt{1 - x^2}} \quad \text{với } x \in [0; 1], \; a \text{ là số dương khác } 1 \text{ cho trước.} \qquad (**)$$

Ta sẽ giải bài toán $(**)$ bằng phương pháp hàm số. Ta có

$$f'(x) = x\ln a \left(\frac{a^x}{x} - \frac{a^{\sqrt{1 - x^2}}}{\sqrt{1 - x^2}}\right).$$

Để giải phương trình $f'(x) = 0$, ta xét hàm số $g(x) = \dfrac{a^x}{x}$, với $x \in (0; 1)$. Khi đó

$$g'(x) = \frac{a^x(x\ln a - 1)}{x^2}, \qquad g'(x) = 0 \iff x = x_0 = \frac{1}{\ln a}.$$

Ta xét các trường hợp sau:

### Trường hợp 1. $0 < a < 1$

Ta có $x_0 < 0 \Rightarrow g'(x) < 0$, với mọi $x \in (0; 1]$, suy ra hàm $g(x)$ nghịch biến trong $(0; 1)$. Vậy $f'(x) = 0 \iff x = \sqrt{1 - x^2} \iff x = \dfrac{1}{\sqrt{2}}$. Ta dễ thấy $f'(x) > 0$ khi $x > \dfrac{1}{\sqrt{2}}$, $f'(x) < 0$ khi $x < \dfrac{1}{\sqrt{2}}$. Do đó

$$f_{\max} = f(0) = 1 + a; \qquad f_{\min} = f\left(\frac{1}{\sqrt{2}}\right) = 2a^{\frac{1}{\sqrt{2}}}.$$

### Trường hợp 2. $1 < a \le e$

Ta có $x_0 \ge 1 \Rightarrow g'(x) < 0$, với mọi $x \in (0; 1)$, suy ra hàm $g(x)$ nghịch biến trong $(0; 1)$. Tương tự $f'(x) = 0$ có nghiệm duy nhất $x = \dfrac{1}{\sqrt{2}}$. Dễ thấy $f'(x) > 0$ khi $x < \dfrac{1}{\sqrt{2}}$, $f'(x) < 0$ khi $x > \dfrac{1}{\sqrt{2}}$. Suy ra GTNN, GTLN của hàm số $f(x)$ là

$$f_{\min} = f(0) = 1 + a; \qquad f_{\max} = f\left(\frac{1}{\sqrt{2}}\right) = 2a^{\frac{1}{\sqrt{2}}}.$$

Còn $a > e$, câu trả lời như thế nào? Không dễ mà có ngay! Nếu tiếp tục khảo sát hàm số $g(x)$ ta cũng đi đến kết quả, nhưng khá phức tạp, vì vậy chúng tôi chọn cách sẽ trình bày sau đây. Quá trình giải bài toán buộc ta phải chia thành các trường hợp sau:

### Trường hợp 3. $e < a \le e^{\sqrt{2}}$

Mấu chốt của bài toán là phải chỉ ra số nghiệm của phương trình

$$\frac{a^x}{x} = \frac{a^{\sqrt{1 - x^2}}}{\sqrt{1 - x^2}}. \qquad (1)$$

Hiển nhiên $x = \dfrac{1}{\sqrt{2}}$ là một nghiệm của PT $(1)$. Ngoài ra PT $(1)$ có nghiệm nào nữa không? Ta hãy đi tìm câu trả lời. Ta có

$$(1) \iff \sqrt{1 - x^2}\, a^x = x\, a^{\sqrt{1 - x^2}} \iff \ln\sqrt{1 - x^2} + x\ln a = \ln x + \sqrt{1 - x^2}\ln a.$$

Đặt $h(x) = \left(x - \sqrt{1 - x^2}\right)\ln a - \left(\ln x - \dfrac{1}{2}\ln(1 - x^2)\right)$ với $x \in (0; 1)$. Ta có

$$h'(x) = \ln a - \frac{1}{x} - \frac{x}{1 - x^2} + \frac{x\ln a}{\sqrt{1 - x^2}} = \frac{1}{x(1 - x^2)}\left(\left(\sqrt{1 - x^2} + x\right)x\sqrt{1 - x^2}\ln a - 1\right).$$

Từ $0 < \sqrt{1 - x^2} + x \le \sqrt{2}$; $0 < x\sqrt{1 - x^2} \le \dfrac{1}{2}$ suy ra

$$\left(\sqrt{1 - x^2} + x\right)x\sqrt{1 - x^2}\ln a - 1 \le \frac{\ln a}{\sqrt{2}} - 1 \le 0 \qquad (2)$$

(do $a \le e^{\sqrt{2}}$). Vậy $h'(x) \le 0$ dẫn đến hàm số $h(x)$ nghịch biến trong $(0; 1)$. Từ đó suy ra phương trình $(1)$ có duy nhất một nghiệm.

Trở lại bài toán, từ chứng minh trên suy ra phương trình $f'(x) = 0$ có duy nhất nghiệm $x = \dfrac{1}{\sqrt{2}}$. Ta thấy khi $x \to 1^-$ thì $\dfrac{a^{\sqrt{1 - x^2}}}{\sqrt{1 - x^2}} \to +\infty$ suy ra $f'(x) < 0$ khi $x > \dfrac{1}{\sqrt{2}}$, $f'(x) > 0$ khi $x < \dfrac{1}{\sqrt{2}}$. Vậy GTLN và GTNN của hàm số $f(x)$ là:

$$f_{\max} = f\left(\frac{1}{\sqrt{2}}\right) = 2a^{\frac{1}{\sqrt{2}}}; \qquad f_{\min} = f(0) = 1 + a.$$

Như vậy bài toán $(*)$ đã nêu trên ứng với $a = 3$ và $a = 4$ (đều nằm trong khoảng $(e; e^{\sqrt{2}})$).

### Trường hợp 4. $a > e^{\sqrt{2}}$

Đây là trường hợp khó khăn nhất của bài toán. Nếu như cứ theo cách ở trường hợp 3 sẽ không ổn vì bất đẳng thức $(2)$ không còn đúng nữa khi $a > e^{\sqrt{2}}$. Ta sẽ chứng minh phương trình $(1)$ có đúng ba nghiệm phân biệt. Hiển nhiên $(1)$ có nghiệm $x_0 = \dfrac{1}{\sqrt{2}}$. Ta vẫn sử dụng hàm số $h(x)$ ở trường hợp 3. Ta có

$$h'(x) = 0 \iff x\sqrt{1 - x^2}\left(x + \sqrt{1 - x^2}\right)\ln a - 1 = 0 \iff x^2(1 - x^2)\left(1 + 2x\sqrt{1 - x^2}\right) = \frac{1}{\ln^2 a} = k. \qquad (3)$$

Do $a > e^{\sqrt{2}}$ nên $0 < k < \dfrac{1}{2}$. Đặt $t = x\sqrt{1 - x^2}$ suy ra $0 < t < \dfrac{1}{2}$. Phương trình $(3)$ trở thành

$$2t^3 + t^2 = k. \qquad (4)$$

Ta thấy hàm $2t^3 + t^2$ đồng biến trên $\left(0; \dfrac{1}{2}\right]$ và cũng nhận giá trị trên $\left(0; \dfrac{1}{2}\right]$, mà $0 < k < \dfrac{1}{2}$ nên PT $(4)$ có duy nhất nghiệm $t_0 \in \left(0; \dfrac{1}{2}\right)$. Xét phương trình

$$t_0 = x\sqrt{1 - x^2} \iff t_0^2 = x^2(1 - x^2), \quad \text{với } t_0^2 \in \left(0; \frac{1}{4}\right). \qquad (5)$$

Xét hàm $x^2(1 - x^2)$ trong $(0; 1)$ ta dễ dàng chỉ ra phương trình $(5)$ có đúng hai nghiệm $x_1, x_2$ khác $\dfrac{1}{\sqrt{2}}$. Hơn thế nữa ta còn có $0 < x_1 < \dfrac{1}{\sqrt{2}} < x_2 < 1$. Vậy phương trình $h'(x) = 0$ có đúng hai nghiệm. Từ đó ta lập được bảng biến thiên của hàm $h(x)$ (Hình 1).

<figure class="thtt-fig">
  <img src="{{ '/public/thtt/387/figures/06-hinh-1.svg' | relative_url }}" alt="Hình 1 — Bảng biến thiên của hàm h(x)">
  <figcaption>Hình 1</figcaption>
</figure>

Nhìn vào bảng ta dễ thấy PT $h(x) = 0$ có ba nghiệm phân biệt: $x_3, \dfrac{1}{\sqrt{2}}, x_4$ và $0 < x_3 < x_1$, $x_2 < x_4 < 1$. Quay trở lại bài toán ban đầu ta có phương trình $(1) \iff h(x) = 0 \iff f'(x) = 0$. Ta thấy rằng nếu $x$ là nghiệm của $f'(x) = 0$ thì $\sqrt{1 - x^2}$ cũng là nghiệm của $f'(x) = 0$, suy ra

$$x_3^2 + x_4^2 = 1. \qquad (6)$$

Rõ ràng khi $x \to 0^+$ thì $\left(\dfrac{a^x}{x} - \dfrac{a^{\sqrt{1 - x^2}}}{\sqrt{1 - x^2}}\right) \to +\infty$, suy ra $f'(x) > 0$ khi $x \in (0; x_3)$. Ta có bảng biến thiên của hàm số $f(x)$ (Hình 2).

<figure class="thtt-fig">
  <img src="{{ '/public/thtt/387/figures/06-hinh-2.svg' | relative_url }}" alt="Hình 2 — Bảng biến thiên của hàm f(x)">
  <figcaption>Hình 2</figcaption>
</figure>

Ta thấy với $e < a < e^{\sqrt{2}}$ thì $2a^{\frac{1}{\sqrt{2}}} > 1 + a$. Với $a > e^{\sqrt{2}}$, bằng việc khảo sát hàm $y = 2x^{\frac{1}{\sqrt{2}}} - x - 1$, ta chứng minh được tồn tại $a_0 > e^{\sqrt{2}}$ sao cho $2a_0^{\frac{1}{\sqrt{2}}} = 1 + a_0$. Từ đó suy ra với $e^{\sqrt{2}} < a < a_0$ thì $2a^{\frac{1}{\sqrt{2}}} > 1 + a$, với $a > a_0$ thì $2a^{\frac{1}{\sqrt{2}}} < 1 + a$. Đặt

$$m = \min\left\{2a^{\frac{1}{\sqrt{2}}}; \; 1 + a\right\}.$$

Do $x_3, x_4$ thỏa mãn $(6)$ nên $f(x_3) = f(x_4) = M$. Vậy trong trường hợp $a > e^{\sqrt{2}}$ thì

$$f_{\max} = f(x_3) = f(x_4) = M \qquad \text{và} \qquad f_{\min} = m.$$

### Nhận xét và mở rộng

- Như vậy bài toán $(**)$ đã được giải một cách trọn vẹn, tuy nhiên theo cách trên thì ở trường hợp 4 ta không thể biểu diễn $x_3, x_4$ theo $a$, cũng như GTLN của $f(x)$. Rất mong bạn đọc tiếp tục suy nghĩ và bổ sung để lời giải hoàn thiện hơn.
- Trong trường hợp 4, $a > e^{\sqrt{2}}$ ta có thể tiếp tục khảo sát hàm $g(x)$. Bằng cách dùng nguyên lí Cantor về dãy đoạn thắt, ta sẽ chứng minh được phương trình $g(x) = g(\sqrt{1 - x^2})$ có hai nghiệm $x_0$ và $\sqrt{1 - x_0^2}$ khác với $\dfrac{1}{\sqrt{2}}$.
- Ta có thể mở rộng thêm bài toán $(**)$ trên như sau: *Tìm GTLN, GTNN của hàm số $f(x) = a^x + a^{\sqrt{1 - x^2}}$ với $x \in [-1; 1]$.* Trường hợp $x \in [0; 1]$ đã xét ở trên. Trường hợp $x \in [-1; 0]$, ta thấy $f'(x)$ có dấu không đổi trên $[-1; 0]$, suy ra hàm số $f(x)$ đơn điệu trên đó, từ đó suy ra GTLN, GTNN của hàm số trên $[-1; 1]$.
