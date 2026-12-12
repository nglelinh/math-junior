---
layout: thtt_article
title: "Nét đẹp trong giải toán tính tích phân khi đưa kỹ thuật tách tích phân vào"
slug: 06-net-dep-trong-giai-toan-tinh-tich-phan-khi-dua-ky-thuat-tach-tich-phan-vao
section: "Chuẩn bị cho kỳ thi Trung học phổ thông Quốc gia"
author: "Phạm Trọng Thư (GV THPT Nguyễn Quang Diêu, Đồng Tháp)"
issue: 468
month: "06"
year: 2016
magazine_pages: "12–15, tiếp tr. 26"
pages: [14, 15, 16, 17, 28]
lang: vi
permalink: /thtt/468/06-net-dep-trong-giai-toan-tinh-tich-phan-khi-dua-ky-thuat-tach-tich-phan-vao/
---

<figure class="thtt-fig">
  <img src="{{ '/public/thtt/468/photos/header-thptqg.webp' | relative_url }}" alt="Chuyên mục Chuẩn bị cho kỳ thi Trung học phổ thông Quốc gia">
</figure>

Những năm gần đây, hầu như trong đề thi toán THPT quốc gia thường có bài toán *tính tích phân*. Đối với học sinh THPT thì *tính tích phân* là một phần mới và khó trong quá trình học và thi. Không phải bất cứ bài toán tích phân nào chúng ta cũng giải được bằng các phương pháp thông thường đã học chẳng hạn phương pháp đổi biến, phương pháp tích phân từng phần,... mà để giải nó ta cần phải phối hợp các phương pháp đó với một số kỹ thuật biến đổi trong đó có kỹ thuật tách tích phân thì hiệu quả mới cao. Về mặt phương pháp luận thì kỹ thuật nêu trên không phải là một phương pháp tính tích phân mà nó chỉ là một kỹ thuật biến đổi nhằm giúp ta chuyển bài toán tính tích phân phức tạp thành nhiều tích phân đơn giản hơn mà ta đã biết cách giải.

Trong phạm vi bài báo này, tôi chỉ đề cập một số công thức tách tích phân thường gặp nhất trong chương trình toán THPT với hi vọng sẽ giúp ích cho học sinh một phần nào về cách tính tích phân khi áp dụng kỹ thuật nêu trên.

---

## I. CÁCH THỨC TÁCH TÍCH PHÂN

Tách tích phân thường được thấy áp dụng cho các bài toán tính tích phân có phân thức tối giản (tức là bậc của tử nhỏ hơn bậc mẫu, còn nếu bài toán có bậc của tử lớn hơn hoặc bằng bậc mẫu thì ta chỉ việc lấy tử số chia cho mẫu số). Do giới hạn của nội dung chương trình toán sơ cấp ở cấp THPT nên chúng tôi chỉ trình bày một số công thức tách mang tính phổ biến.

Khi gặp biểu thức $g(x)$ dưới dấu tích phân có dạng:

1) $g(x) = \dfrac{f(x)}{(x^m - a)(x^m - b)}$ $(a, b \in \mathbb{R};\; m \in \mathbb{N}^*)$, ta phân tích

$$g(x) = \frac{1}{a - b}\left(\frac{f(x)}{x^m - a} - \frac{f(x)}{x^m - b}\right).$$

2) $g(x) = \dfrac{f(x)}{(ax + b)^m (cx^2 + dx + e)^n}$ $(a, b, c, d, e \in \mathbb{R};\; m, n \in \mathbb{N}^*)$, ta tiến hành:

- Phân tích

$$g(x) = \frac{A_1}{(ax + b)^m} + \frac{A_2}{(ax + b)^{m-1}} + \dots + \frac{A_m}{(ax + b)^1} + \frac{B_1x + C_1}{(cx^2 + dx + e)^n} + \frac{B_2x + C_2}{(cx^2 + dx + e)^{n-1}} + \dots + \frac{B_nx + C_n}{(cx^2 + dx + e)^1}.$$

- Tìm $A_1, A_2, \dots, A_m; B_1, B_2, \dots, B_n; C_1, C_2, \dots, C_n$ bằng phương pháp đồng nhất thức tử số của $2$ vế, tức là chúng ta quy đồng phân thức ở vế phải vừa tách rồi nhóm những đối số cùng bậc thành một nhóm, tiếp theo cho hệ số của những đối số cùng bậc ở hai vế bằng nhau ta được hệ nhiều ẩn. Giải hệ này ta tìm được $A_1, A_2, \dots, A_m; B_1, B_2, \dots, B_n; C_1, C_2, \dots, C_n$. Trên cơ sở đó chúng ta đã tách phân thức ban đầu thành $(m + n)$ phân thức nhỏ.

Tuy nhiên ta có thể tìm $A_1, A_2, \dots, A_m; B_1, B_2, \dots, B_n; C_1, C_2, \dots, C_n$ bằng cách khác mà chúng tôi sẽ trình bày cho các em ở phần thí dụ minh họa.

3) $g(x) = \dfrac{a\sin x + b\cos x}{c\sin x + d\cos x}$ $(a, b, c, d \in \mathbb{R})$, ta phân tích

$$g(x) = A\left(\frac{c\sin x + d\cos x}{c\sin x + d\cos x}\right) + B\left(\frac{c\cos x - d\sin x}{c\sin x + d\cos x}\right).$$

Việc tìm $A, B$ thực hiện tương tự như mục I.2.

4) $g(x) = \dfrac{a\sin x + b\cos x + e}{c\sin x + d\cos x + h}$ $(a, b, c, d, e, h \in \mathbb{R})$, ta phân tích

$$g(x) = A\left(\frac{c\sin x + d\cos x + h}{c\sin x + d\cos x + h}\right) + B\left(\frac{c\cos x - d\sin x}{c\sin x + d\cos x + h}\right) + C\left(\frac{1}{c\sin x + d\cos x + h}\right).$$

Việc tìm $A, B, C$ thực hiện tương tự như mục I.2.

---

## II. MỘT SỐ THÍ DỤ MINH HỌA

### 1. Tính tích phân hàm số hữu tỉ bằng kỹ thuật tách tích phân

#### Thí dụ 1. Tính tích phân

$$I = \int_0^1 \frac{dx}{(x + 2)(4x^2 + 16x + 15)}.$$

**Lời giải.** Theo công thức tách tích phân ta có:

$$\frac{1}{(x + 2)(4x^2 + 16x + 15)} = \frac{1}{(x + 2)(2x + 3)(2x + 5)} = \frac{A}{x + 2} + \frac{B}{2x + 3} + \frac{C}{2x + 5}.$$

Quy đồng rồi bỏ mẫu số chung $(x + 2)(2x + 3)(2x + 5)$ hai vế ta được:

$$1 = A(2x + 3)(2x + 5) + B(x + 2)(2x + 5) + C(x + 2)(2x + 3) \quad (*)$$

hay

$$1 = (4A + 2B + 2C)x^2 + (16A + 9B + 7C)x + 15A + 10B + 6C.$$

Đồng nhất thức $2$ vế ta được hệ phương trình

$$\begin{cases} 4A + 2B + 2C = 0 \\ 16A + 9B + 7C = 0 \\ 15A + 10B + 6C = 1 \end{cases} \Leftrightarrow \begin{cases} A = -1 \\ B = 1 \\ C = 1. \end{cases}$$

Như vậy tích phân $I$ sẽ tách thành ba phần nhỏ

$$I = -\int_0^1 \frac{dx}{x + 2} + \int_0^1 \frac{dx}{2x + 3} + \int_0^1 \frac{dx}{2x + 5}$$

$$= -\ln|x + 2|\Big|_0^1 + \frac{1}{2}\ln|2x + 3|\Big|_0^1 + \frac{1}{2}\ln|2x + 5|\Big|_0^1 = \frac{1}{2}\ln\frac{7}{27} + \ln 2.$$

*Nhận xét.* Ta có thể tìm $A, B, C$ ở đẳng thức $(*)$ bằng cách cho những giá trị $x$ tùy ý. Để thuận lợi ta thường cho $x$ những giá trị là nghiệm của mẫu số. Khi đó ta sẽ tính được các hệ số $A, B, C$. Chẳng hạn

- Cho $x = -2 \Rightarrow 1 = A(-1) \Rightarrow A = -1$.
- Cho $x = -\dfrac{3}{2} \Rightarrow B = 1$.
- Cho $x = -\dfrac{5}{2} \Rightarrow C = 1$.

---

### 2. Tính tích phân bằng cách phối hợp kỹ thuật tách tích phân với phương pháp đổi biến số

#### Thí dụ 2. Tính tích phân

$$I = \int_{-1}^1 \frac{|x|}{(2016^x + 1)(x^4 - x^2 - 12)}\,dx.$$

**Lời giải.** Ta có

$$I = \int_{-1}^0 \frac{|x|}{(2016^x + 1)(x^4 - x^2 - 12)}\,dx + \int_0^1 \frac{|x|}{(2016^x + 1)(x^4 - x^2 - 12)}\,dx. \quad (1)$$

Xét tích phân $J = \displaystyle\int_{-1}^0 \frac{|x|}{(2016^x + 1)(x^4 - x^2 - 12)}\,dx$.

Đặt $x = -t \Rightarrow dx = -dt$. Đổi cận: với $x = -1$ thì $t = 1$; với $x = 0$ thì $t = 0$.

Khi đó

$$J = -\int_1^0 \frac{|-t|}{(2016^{-t} + 1)(t^4 - t^2 - 12)}\,dt = \int_0^1 \frac{|x|\cdot 2016^x}{(2016^x + 1)(x^4 - x^2 - 12)}\,dx. \quad (2)$$

Thay $(2)$ vào $(1)$ ta được

$$I = \int_0^1 \frac{|x|\cdot 2016^x}{(2016^x + 1)(x^4 - x^2 - 12)}\,dx + \int_0^1 \frac{|x|}{(2016^x + 1)(x^4 - x^2 - 12)}\,dx$$

$$= \int_0^1 \frac{(2016^x + 1)|x|}{(2016^x + 1)(x^4 - x^2 - 12)}\,dx = \int_0^1 \frac{x}{x^4 - x^2 - 12}\,dx.$$

Đặt $u = x^2 \Rightarrow du = 2x\,dx$. Đổi cận: với $x = 0$ thì $u = 0$; với $x = 1$ thì $u = 1$. Khi đó

$$I = \frac{1}{2}\int_0^1 \frac{du}{u^2 - u - 12} = \frac{1}{2}\int_0^1 \frac{du}{(u + 3)(u - 4)}$$

$$= \frac{1}{14}\left(\int_0^1 \frac{du}{u - 4} - \int_0^1 \frac{du}{u + 3}\right) = \frac{1}{14}\ln\left|\frac{u - 4}{u + 3}\right|\Bigg|_0^1 = \frac{1}{7}\ln\frac{3}{4}.$$

*Nhận xét.* Do biểu thức dưới dấu tích phân của bài toán nêu trên là một phân thức nên ta thường có $2$ hướng giải quyết đó là rút gọn hoặc tách ra thành những tích phân nhỏ. Ở bài toán tích phân trên ta chọn theo hướng thứ hai là phân tích nó thành tổng của hai tích phân. Sau đó ta chọn một tích phân trong phân tích đó để sử dụng phương pháp đổi biến nhằm chuyển bài toán đã cho về bài toán mới có cách giải đơn giản hơn thông qua kỹ thuật tách tích phân ở mục I.1.

---

#### Thí dụ 3. Tính tích phân

$$I = \int_0^{\ln 6} \frac{e^x}{4\sqrt{3 + e^x} + 3e^x + 10}\,dx.$$

**Lời giải.** Đặt $t = \sqrt{3 + e^x} \Rightarrow t^2 = 3 + e^x \Rightarrow 2t\,dt = e^x\,dx$.

Đổi cận: với $x = 0$ thì $t = 2$; với $x = \ln 6$ thì $t = 3$. Khi đó

$$I = \int_2^3 \frac{2t\,dt}{4t + 3(t^2 - 3) + 10} = 2\int_2^3 \frac{t\,dt}{3t^2 + 4t + 1}$$

$$= 2\int_2^3 \frac{t\,dt}{(t + 1)(3t + 1)} = \int_2^3 \left(\frac{1}{t + 1} - \frac{1}{3t + 1}\right)dt$$

$$= \left(\ln|t + 1| - \frac{1}{3}\ln|3t + 1|\right)\Bigg|_2^3 = \ln\frac{4}{3} + \frac{1}{3}\cdot\ln\frac{7}{10}.$$

---

#### Thí dụ 4. Tính tích phân

$$I = \int_0^{\frac{\pi}{2}} \frac{\sin x + 7\cos x + 6}{4\sin x + 3\cos x + 5}\,dx.$$

**Lời giải.** Theo công thức I.4

$$\frac{\sin x + 7\cos x + 6}{4\sin x + 3\cos x + 5} = A\left(\frac{4\sin x + 3\cos x + 5}{4\sin x + 3\cos x + 5}\right) + B\left(\frac{4\cos x - 3\sin x}{4\sin x + 3\cos x + 5}\right) + C\left(\frac{1}{4\sin x + 3\cos x + 5}\right)$$

$$\Leftrightarrow \sin x + 7\cos x + 6 = (4A - 3B)\sin x + (3A + 4B)\cos x + (5A + C).$$

Đồng nhất thức $2$ vế ta được hệ phương trình

$$\begin{cases} 4A - 3B = 1 \\ 3A + 4B = 7 \\ 5A + C = 6 \end{cases} \Leftrightarrow A = B = C = 1.$$

Như vậy tích phân $I$ sẽ tách thành ba phần nhỏ

$$I = \int_0^{\frac{\pi}{2}} dx + \int_0^{\frac{\pi}{2}} \frac{d(4\sin x + 3\cos x + 5)}{4\sin x + 3\cos x + 5} + \int_0^{\frac{\pi}{2}} \frac{dx}{4\sin x + 3\cos x + 5}$$

$$= \left(x + \ln|4\sin x + 3\cos x + 5|\right)\Big|_0^{\frac{\pi}{2}} + J = \frac{\pi}{2} + \ln\frac{9}{8} + J$$

với $J = \displaystyle\int_0^{\frac{\pi}{2}} \frac{dx}{4\sin x + 3\cos x + 5}$. Đặt $t = \tan\dfrac{x}{2} \Rightarrow dx = \dfrac{2\,dt}{1 + t^2}$. Đổi cận: với $x = 0$ thì $t = 0$; với $x = \dfrac{\pi}{2}$ thì $t = 1$. Khi đó

$$J = \int_0^1 \frac{dt}{(t + 2)^2} = -\frac{1}{t + 2}\Bigg|_0^1 = \frac{1}{6}.$$

Vậy $I = \dfrac{\pi}{2} + \ln\dfrac{9}{8} + \dfrac{1}{6}$.

---

### 3. Tính tích phân bằng cách phối hợp kỹ thuật tách tích phân với phương pháp tích phân từng phần

#### Thí dụ 5. Tính tích phân

$$I = \int_0^1 \frac{\ln(4x^2 + 16x + 15)}{(x + 2)^3}\,dx.$$

**Lời giải.** Đặt $\begin{cases} u = \ln(4x^2 + 16x + 15) \\ dv = \dfrac{dx}{(x + 2)^3} \end{cases} \Rightarrow \begin{cases} du = \dfrac{8(x + 2)}{4x^2 + 16x + 15}\,dx \\ v = -\dfrac{1}{2(x + 2)^2}. \end{cases}$

Áp dụng phương pháp tích phân từng phần ta có

$$I = -\frac{\ln(4x^2 + 16x + 15)}{2(x + 2)^2}\Bigg|_0^1 + 4\int_0^1 \frac{dx}{(x + 2)(4x^2 + 16x + 15)} = -\frac{\ln 35}{18} + \frac{\ln 15}{8} + 4J.$$

Mà $J = \displaystyle\int_0^1 \frac{dx}{(x + 2)(4x^2 + 16x + 15)} = \frac{1}{2}\ln\frac{7}{27} + \ln 2$ (kết quả bài toán tích phân ở thí dụ 1) nên

$$I = -\frac{\ln 35}{18} + \frac{\ln 15}{8} + \ln\frac{784}{729}.$$

*Nhận xét.* Cảm nhận đầu tiên về bài tích phân này thuộc dạng khá quen thuộc, đó là sử dụng phương pháp tích phân từng phần để giải quyết. Sau khi đã đưa phương pháp trên vào bài toán thì trong bài toán lại xuất hiện thêm bài tích phân mới, để giải quyết nó các em cần phải nắm vững kỹ thuật tách tích phân được nêu ở I.2.

---

### 4. Tính tích phân bằng cách phối hợp kỹ thuật tách tích phân với nhiều phương pháp khác nhau

#### Thí dụ 6. Tính tích phân

$$I = \int_0^{\ln 5} \frac{e^x}{e^x + 3}\left(\sqrt{e^x - 1} + \frac{x}{e^x + 3}\right)dx.$$

**Lời giải.** Ta có

$$I = \int_0^{\ln 5} \frac{e^x\sqrt{e^x - 1}}{e^x + 3}\,dx + \int_0^{\ln 5} \frac{xe^x}{(e^x + 3)^2}\,dx = J + K.$$

- Tính $J = \displaystyle\int_0^{\ln 5} \frac{e^x\sqrt{e^x - 1}}{e^x + 3}\,dx$.

Đặt $t = \sqrt{e^x - 1},\; x \in [0; \ln 5] \Rightarrow t^2 = e^x - 1 \Rightarrow 2t\,dt = e^x\,dx$.

Đổi cận: với $x = 0$ thì $t = 0$; với $x = \ln 5$ thì $t = 2$.

Khi đó

$$J = 2\int_0^2 \frac{t^2\,dt}{t^2 + 4} = 2\int_0^2 dt - 8\int_0^2 \frac{dt}{t^2 + 4} = 4 - 8\int_0^2 \frac{dt}{t^2 + 4} = 4 - 8A.$$

- Tính $A = \displaystyle\int_0^2 \frac{dt}{t^2 + 4}$.

Đặt $t = 2\tan u \Rightarrow dt = 2(1 + \tan^2 u)\,du$. Ta có

$$A = \int_0^{\frac{\pi}{4}} \frac{2(1 + \tan^2 u)}{4(1 + \tan^2 u)}\,du = \frac{u}{2}\Bigg|_0^{\frac{\pi}{4}} = \frac{\pi}{8}.$$

Suy ra $J = 4 - \pi$.

- Tính $K = \displaystyle\int_0^{\ln 5} \frac{xe^x}{(e^x + 3)^2}\,dx$.

Đặt $\begin{cases} u = x \\ dv = \dfrac{e^x}{(e^x + 3)^2}\,dx \end{cases} \Rightarrow \begin{cases} du = dx \\ v = -\dfrac{1}{e^x + 3}. \end{cases}$

Áp dụng phương pháp tích phân từng phần ta có

$$K = -\frac{x}{e^x + 3}\Bigg|_0^{\ln 5} + \int_0^{\ln 5} \frac{dx}{e^x + 3} = -\frac{\ln 5}{8} + B.$$

- Tính $B = \displaystyle\int_0^{\ln 5} \frac{dx}{e^x + 3}$. Đặt $t = e^x \Rightarrow dt = e^x\,dx$.

Khi đó

$$B = \int_1^5 \frac{dt}{t(t + 3)} = \frac{1}{3}\int_1^5 \left(\frac{1}{t} - \frac{1}{t + 3}\right)dt = \frac{1}{3}\ln\left|\frac{t}{t + 3}\right|\Bigg|_1^5 = \frac{\ln 5}{3} - \frac{\ln 2}{3}.$$

Suy ra $K = -\dfrac{\ln 5}{8} + \dfrac{\ln 5}{3} - \dfrac{\ln 2}{3} = \dfrac{5\ln 5}{24} - \dfrac{\ln 2}{3}$.

Vậy $I = J + K = 4 - \pi + \dfrac{5\ln 5}{24} - \dfrac{\ln 2}{3}$.

*Nhận xét.* Bài tích phân này cũng thuộc dạng khá quen thuộc. Bản chất $I$ gộp từ $2$ phần:

$$\begin{cases} J = \displaystyle\int_0^{\ln 5} \frac{e^x\sqrt{e^x - 1}}{e^x + 3}\,dx \\ K = \displaystyle\int_0^{\ln 5} \frac{xe^x}{(e^x + 3)^2}\,dx. \end{cases}$$

Với $J$ chỉ cần sử dụng phương pháp đổi biến và lượng giác hóa để giải quyết. Với $K$ thì yêu cầu kiến thức chúng ta vững vàng hơn, đó là sử dụng phương pháp đổi biến số có phối hợp kỹ thuật tách tích phân được nêu ở I.1 để giải quyết. Nhìn chung bài này giống như bài kiểm tra mức độ kiến thức sách giáo khoa thuộc chương trình nâng cao.

---

#### Thí dụ 7. Tính tích phân

$$I = \int_0^3 (x + 2)\left(\frac{4x - 2 + (x^3 + 2x^2 + x + 2)|x^2 - 3x + 2|}{x^4 + 4x^3 + 5x^2 + 4x + 4}\right)dx.$$

**Lời giải.** Ta có

$$I = \int_0^3 (x + 2)\left(\frac{4x - 2 + (x + 2)(x^2 + 1)|x^2 - 3x + 2|}{(x + 2)^2(x^2 + 1)}\right)dx$$

$$= \int_0^3 \frac{4x - 2}{(x + 2)(x^2 + 1)}\,dx + \int_0^3 |x^2 - 3x + 2|\,dx = J + K.$$

- Tính $J = \displaystyle\int_0^3 \frac{4x - 2}{(x + 2)(x^2 + 1)}\,dx$. Ta có

$$J = \int_0^3 \frac{2x}{x^2 + 1}\,dx - 2\int_0^3 \frac{dx}{x + 2} = \int_0^3 \frac{d(x^2 + 1)}{x^2 + 1} - 2\int_0^3 \frac{dx}{x + 2}$$

$$= \ln(x^2 + 1)\Big|_0^3 - 2\ln(x + 2)\Big|_0^3 = \ln\frac{8}{5}.$$

- Tính $K = \displaystyle\int_0^3 |x^2 - 3x + 2|\,dx$. Ta có

$$K = \int_0^1 |x^2 - 3x + 2|\,dx + \int_1^2 |x^2 - 3x + 2|\,dx + \int_2^3 |x^2 - 3x + 2|\,dx$$

$$= \int_0^1 (x^2 - 3x + 2)\,dx - \int_1^2 (x^2 - 3x + 2)\,dx + \int_2^3 (x^2 - 3x + 2)\,dx$$

$$= \left(\frac{x^3}{3} - \frac{3x^2}{2} + 2x\right)\Bigg|_0^1 - \left(\frac{x^3}{3} - \frac{3x^2}{2} + 2x\right)\Bigg|_1^2 + \left(\frac{x^3}{3} - \frac{3x^2}{2} + 2x\right)\Bigg|_2^3 = \frac{11}{6}.$$

Vậy $I = J + K = \ln\dfrac{8}{5} + \dfrac{11}{6}$.

*Nhận xét.* Để giải quyết các bài toán có dạng tương tự trên thì ngoài việc nhận xét như thí dụ 6, các em cần nắm thêm một số kiến thức về dấu của nhị thức bậc nhất, tam thức bậc hai hoặc dấu của hàm lượng giác... nhằm để phá giá trị tuyệt đối ở những loại tích phân các hàm số chứa giá trị tuyệt đối.

---

## BÀI TẬP TỰ LUYỆN *(tiếp theo, trang 26)*

1. Tính tích phân $I = \displaystyle\int_1^2 \frac{x - 3}{x(x^2 + 3x + 2)}\,dx.$
2. Tính tích phân $I = \displaystyle\int_0^1 \frac{dx}{x^4 - 8x^2 - 9}.$
3. Tính tích phân $I = \displaystyle\int_{\ln 3}^{\ln 5} \frac{dx}{6e^x + e^{-x} - 5}.$
4. Tính tích phân $I = \displaystyle\int_1^2 \frac{2x^4 + 7x^3 + 9x^2 + 5x + 1 + 2\ln x}{(x + 1)^3}\,dx.$
5. Tính tích phân $I = \displaystyle\int_{\frac{\pi}{6}}^{\frac{\pi}{3}} \frac{\sin 2x - 3\cos x}{13 - \cos 2x - 10\sin x}\,dx.$
6. Tính tích phân $I = \displaystyle\int_{\frac{\pi}{6}}^{\frac{\pi}{3}} \frac{7\sin 2x - 8\cos x}{2\sin^3 x - 6\sin x + 4}\,dx.$
7. Tính tích phân $I = \displaystyle\int_0^1 e^x\left(\frac{x}{(3e^x + 1)^2} + |e^x - x - 1|\right)dx.$
