---
layout: thtt_article
title: "Xác định tham số để hàm đa thức đơn điệu trên một khoảng cho trước"
slug: 05-xac-dinh-tham-so-de-ham-da-thuc-don-dieu-tren-mot-khoang-cho-truoc
section: "Chuẩn bị cho kỳ thi Trung học phổ thông Quốc gia"
author: "Văn Phú Quốc (GV THPT chuyên Nguyễn Bỉnh Khiêm, Quảng Nam)"
issue: 464
month: "02"
year: 2016
magazine_pages: "8–11"
pages: [10, 11, 12, 13]
lang: vi
permalink: /thtt/464/05-xac-dinh-tham-so-de-ham-da-thuc-don-dieu-tren-mot-khoang-cho-truoc/
---

<figure class="thtt-fig">
  <img src="{{ '/public/thtt/464/photos/header-thptqg.webp' | relative_url }}" alt="Chuyên mục Chuẩn bị cho kỳ thi Trung học phổ thông Quốc gia">
</figure>

*Bài toán xác định tham số để hàm đa thức đơn điệu trên một khoảng cho trước có lẽ là một bài toán quen thuộc trong các đề thi tuyển sinh Đại học từ xưa đến giờ. Chúng ta nói là "quen thuộc" nhưng đôi khi dạng toán này rất "xa lạ" và mang đến thật nhiều khó khăn đối với số đông các em học sinh THPT. Tại sao vậy? Bởi vì các em học sinh thường hay quên các kiến thức hỗ trợ như là: định lý về dấu của tam thức bậc hai, điều kiện để tam thức bậc hai không đổi dấu trên $\mathbb{R}$, so sánh các nghiệm của phương trình bậc hai đối với một số $\alpha$ nào đó,... đồng thời các em chưa khéo léo trong việc vận dụng các kiến thức về đạo hàm có liên quan. Nhằm giúp các em học sinh tự tin khi đối mặt với kỳ thi THPT Quốc gia 2015, trong bài báo ngắn này tôi xin nhắc lại vài kiến thức hỗ trợ, những phương pháp chung và phân tích - bình luận một số bài toán điển hình.*

## I. Phương pháp

**1.** Ta thực hiện theo các bước sau đây:
- *Bước 1:* Tìm tập xác định của hàm số.
- *Bước 2:* Tính đạo hàm $y'$.
- *Bước 3:* Lập luận cho các trường hợp mà bài toán yêu cầu.

**2.** Để vận dụng tốt phương pháp này ta cần nắm vững một số kiến thức liên quan đến định lý về dấu của tam thức bậc hai.

### 2.1. Định lý về dấu của tam thức bậc hai
Cho tam thức bậc hai $f(x) = ax^2 + bx + c$. Khi đó:
- Nếu $\Delta < 0$ thì $af(x) > 0,\; \forall x \in \mathbb{R}$.
- Nếu $\Delta = 0$ thì $af(x) > 0,\; \forall x \ne -\dfrac{b}{2a}$.
- Nếu $\Delta > 0$ (giả sử $f(x)$ có $2$ nghiệm phân biệt $x_1 < x_2$) thì $af(x) < 0,\; \forall x \in (x_1; x_2)$ và $af(x) > 0,\; \forall x \in (-\infty; x_1) \cup (x_2; +\infty)$.

### 2.2. Điều kiện để tam thức bậc hai không đổi dấu trên $\mathbb{R}$
Cho tam thức bậc hai $f(x) = ax^2 + bx + c$. Khi đó ta có:
- $f(x) > 0,\; \forall x \in \mathbb{R} \Leftrightarrow \begin{cases} \Delta < 0 \\ a > 0 \end{cases}$
- $f(x) < 0,\; \forall x \in \mathbb{R} \Leftrightarrow \begin{cases} \Delta < 0 \\ a < 0 \end{cases}$
- $f(x) \ge 0,\; \forall x \in \mathbb{R} \Leftrightarrow \begin{cases} \Delta \le 0 \\ a > 0 \end{cases}$
- $f(x) \le 0,\; \forall x \in \mathbb{R} \Leftrightarrow \begin{cases} \Delta \le 0 \\ a < 0 \end{cases}$

### 2.3. So sánh các nghiệm của một phương trình bậc hai với số $0$
Cho phương trình bậc hai $ax^2 + bx + c = 0$. Khi đó:
- $f(x)$ có hai nghiệm $x_1, x_2$ thỏa mãn $x_1 < 0 < x_2 \Leftrightarrow P < 0$.
- $f(x)$ có hai nghiệm $x_1, x_2$ thỏa mãn $0 < x_1 < x_2 \Leftrightarrow \begin{cases} \Delta > 0 \\ P > 0 \\ S > 0 \end{cases}$
- $f(x)$ có hai nghiệm $x_1, x_2$ thỏa mãn $x_1 < x_2 < 0 \Leftrightarrow \begin{cases} \Delta > 0 \\ P > 0 \\ S < 0 \end{cases}$

Để ý rằng nếu đề yêu cầu so sánh các nghiệm của một phương trình bậc hai với số $\alpha \ne 0$ ta làm như sau:

Đặt $t = x - \alpha$, phương trình: $ax^2 + bx + c = 0$ trở thành phương trình $a_1 t^2 + b_1 t + c_1 = 0$.

Khi đó bài toán quy về so sánh các nghiệm của một phương trình bậc hai với số $0$.

---

## II. Phân tích, bình luận một số bài toán điển hình

### Bài toán 1
Tìm $m$ để hàm số: $y = \dfrac{1}{3}x^3 + (2m - 1)x^2 + (m + 1)x + m^3 + 3m^2 - m + 1$ đồng biến trên $\mathbb{R}$.

**Lời giải.** Trước hết tính đạo hàm: $y' = x^2 + 2(2m - 1)x + m + 1$.

Áp dụng định lý về hàm số đơn điệu chúng ta lập luận như sau:

Hàm số đồng biến trên $\mathbb{R}$ khi và chỉ khi $y' \ge 0,\; \forall x \in \mathbb{R}$ hay $x^2 + 2(2m - 1)x + m + 1 \ge 0,\; \forall x \in \mathbb{R}$ $(*)$.

Sử dụng *điều kiện để tam thức bậc hai không đổi dấu trên $\mathbb{R}$* vừa nêu ở trên ta đưa $(*)$ đến điều kiện tương đương:

$$\Delta' \le 0 \Leftrightarrow (2m - 1)^2 - m - 1 \le 0$$

$$\Leftrightarrow 4m^2 - 5m \le 0 \Leftrightarrow 0 \le m \le \frac{5}{4}.$$

Vậy các giá trị cần tìm của $m$ là $0 \le m \le \dfrac{5}{4}$.

---

### Bài toán 2
Tìm $m$ để hàm số $y = 4x^3 + (m + 3)x^2 + mx + 4m^3 - m^2$ đồng biến trên khoảng $[0; +\infty)$.

Đối với bài toán này, chúng tôi xin trình bày ba hướng giải quyết để các em học sinh tham khảo. Hy vọng các em sẽ lựa chọn cho mình được một hướng giải quyết tối ưu nhất.

Trước hết ta cần tìm tập xác định và tính sẵn đạo hàm:
- Tập xác định: $D = \mathbb{R}$.
- Đạo hàm $y' = 12x^2 + 2(m + 3)x + m$.

**Hướng thứ 1.** Hàm số đồng biến trên khoảng $[0; +\infty) \Leftrightarrow y' \ge 0,\; \forall x \in [0; +\infty) \Leftrightarrow$ PT $y' = 0$ vô nghiệm hoặc có nghiệm kép hoặc PT $y' = 0$ có nghiệm $x_1, x_2$ thỏa mãn $x_1 < x_2 \le 0$

$$\Leftrightarrow \left[\begin{array}{l} \Delta' \le 0 \\ \begin{cases} \Delta' > 0 \\ S < 0 \\ P \ge 0 \end{cases} \end{array}\right. \Leftrightarrow \left[\begin{array}{l} (m - 3)^2 \le 0 \\ \begin{cases} (m - 3)^2 > 0 \\ -\dfrac{m+3}{6} < 0 \\ \dfrac{m}{12} \ge 0 \end{cases} \end{array}\right. \Leftrightarrow \left[\begin{array}{l} m = 3 \\ \begin{cases} m \ne 3 \\ m > -3 \\ m \ge 0 \end{cases} \end{array}\right. \Leftrightarrow m \ge 0.$$

Vậy $m \ge 0$ thỏa mãn yêu cầu bài toán.

*(Chú ý. Khi gặp hệ bất phương trình các em học sinh cần cẩn thận hơn trong những thao tác sử dụng phép hợp, phép giao các tập nghiệm).*

**Hướng thứ 2.** Chịu khó quan sát, chúng ta sẽ thấy phương trình $y' = 0$ luôn có nghiệm $x = -\dfrac{1}{2},\; x = -\dfrac{m}{6}$.

Hàm số đồng biến trên khoảng $[0; +\infty) \Leftrightarrow y' \ge 0,\; \forall x \in [0; +\infty) \Leftrightarrow$ PT $y' = 0$ có nghiệm kép hoặc PT $y' = 0$ có nghiệm $x_1, x_2$ thỏa mãn $x_1 < x_2 \le 0$

$$\Leftrightarrow \left[\begin{array}{l} \Delta = 0 \\ -\dfrac{1}{2} < -\dfrac{m}{6} \le 0 \\ -\dfrac{m}{6} < -\dfrac{1}{2} \le 0 \end{array}\right. \Leftrightarrow \left[\begin{array}{l} m = 3 \\ 0 \le m < 3 \\ m > 3 \end{array}\right. \Leftrightarrow m \ge 0.$$

Vậy $m \ge 0$ thỏa mãn yêu cầu bài toán.

**Hướng thứ 3.** Hàm số đồng biến trên khoảng $[0; +\infty)$

$$\Leftrightarrow y' \ge 0,\; \forall x \in [0; +\infty)$$

$$\Leftrightarrow 12x^2 + 2(m + 3)x + m \ge 0,\; \forall x \in [0; +\infty)$$

$$\Leftrightarrow m(2x + 1) \ge -12x^2 - 6x,\; \forall x \in [0; +\infty)$$

$$\Leftrightarrow m \ge -6x,\; \forall x \in [0; +\infty) \Leftrightarrow m \ge \max_{x \in [0; +\infty)} (-6x) = 0.$$

Vậy $m \ge 0$ thỏa mãn yêu cầu bài toán.

---

### Bài toán 3
Tìm $m$ để hàm số: $y = -\dfrac{1}{3}x^3 + (m - 1)x^2 + (m + 3)x - 4m^3 + 2m^2 - 7m + \dfrac{2}{3}$ đồng biến trên khoảng $(0; 3)$.

**Lời giải.**
- Tập xác định: $D = \mathbb{R}$.
- Đạo hàm $y' = -x^2 + 2(m - 1)x + (m + 3)$.
- Hàm số đã cho đồng biến trên khoảng $(0; 3) \Leftrightarrow y' \ge 0,\; \forall x \in (0; 3)$.
- Vì hàm số $y'(x)$ liên tục tại $x = 0, x = 3$ nên

$$y' \ge 0,\; \forall x \in (0; 3) \Leftrightarrow y' \ge 0,\; \forall x \in [0; 3]$$

$$\Leftrightarrow m(2x + 1) \ge x^2 + 2x - 3,\; \forall x \in [0; 3] \quad (\text{mục đích là cô lập tham số } m)$$

$$\Leftrightarrow m \ge \frac{x^2 + 2x - 3}{2x + 1},\; \forall x \in [0; 3]$$

(do $2x + 1 > 0,\; \forall x \in [0; 3]$ nên khi chia cả 2 vế của bất phương trình trên cho $2x + 1$ không làm đổi dấu)

$$\Leftrightarrow m \ge \max_{x \in [0; 3]} g(x) \quad \text{với } g(x) = \frac{x^2 + 2x - 3}{2x + 1}.$$

Vấn đề còn lại là chúng ta đi tìm giá trị lớn nhất của hàm số $g(x) = \dfrac{x^2 + 2x - 3}{2x + 1}$ trên đoạn $[0; 3]$. Đây là một bài toán về cực trị quá quen thuộc đối với tất cả các em học sinh lớp 12.

Ta có: $g'(x) = \dfrac{2x^2 + 2x + 8}{(2x + 1)^2} > 0,\; \forall x \in [0; 3]$.

Điều này dẫn đến việc $g(x)$ đồng biến trên $[0; 3]$. Do đó: $\max\limits_{x \in [0; 3]} g(x) = g(3) = \dfrac{12}{7}$.

Vậy $m \ge \dfrac{12}{7}$ thỏa mãn yêu cầu bài toán.

Chúng ta nhận thấy rằng việc giải bài toán này bằng phương pháp hàm số là một phương pháp giải tối ưu. Nó đơn giản hơn phương pháp tam thức bậc hai rất nhiều. Bởi vì nếu sử dụng phương pháp tam thức bậc hai chúng ta sẽ quy về việc so sánh các nghiệm của một phương trình bậc hai đối với hai số $\alpha$, đó là: $\alpha = 0,\; \alpha = 3$, vô cùng vất vả.

---

### Bài toán 4
Tìm $m$ để hàm số $y = \dfrac{1}{3}(m^2 - 1)x^3 + (m - 1)x^2 - 2x + \sqrt[3]{m} + 2^m$ nghịch biến trên khoảng $(-\infty; 2)$.

Nhận thấy bài toán này không thể cô lập tham số $m$ một cách dễ dàng như bài toán trên nên chúng ta hãy từ bỏ ý định sử dụng phương pháp hàm số mà nên tiến hành giải bằng phương pháp tam thức bậc hai. Như vậy, các em học sinh có thể thấy rằng việc khẳng định một phương pháp giải toán nào đó là tối ưu không phải chuyện đơn giản. Phải tùy vào từng tình huống toán, các em mới có thể có những nhận xét, đánh giá một cách khách quan được. Chúng tôi hy vọng rằng các em có thể khéo léo lựa chọn cho mình một phương pháp giải an toàn, chắc chắn nhất. Bây giờ chúng ta giải bài toán này các em nhé!

- Tập xác định: $D = \mathbb{R}$.
- Đạo hàm: $y' = (m^2 - 1)x^2 + 2(m - 1)x - 2$.

Đến đây thường có nhiều học sinh vội vàng sử dụng kiến thức về tam thức bậc hai đã bỏ sót mất trường hợp $m = \pm 1$, thật là đáng tiếc. Vì vậy, các em cần phải cẩn thận để khắc phục tình trạng này.

Bây giờ ta xem xét từng trường hợp như sau:

- *Trường hợp:* $m^2 - 1 = 0 \Leftrightarrow m = \pm 1$.
  - Với $m = 1$ thì $y = -2x + 3$ ($y' = -2 < 0,\; \forall x \in \mathbb{R}$). Suy ra hàm số luôn nghịch biến trên khoảng $(-\infty; 2)$.
  - Với $m = -1$ thì $y = -2x^2 - 2x - \dfrac{1}{2}$; $y' = -4x - 2 < 0 \Leftrightarrow x > -\dfrac{1}{2}$. Suy ra hàm không nghịch biến trên khoảng $(-\infty; 2)$.
- *Trường hợp:* $m^2 - 1 \ne 0 \Leftrightarrow m \ne \pm 1$.

Chắc chắn rằng ta sẽ quy về dạng toán so sánh các nghiệm của một phương trình bậc hai với số $\alpha \ne 0$ mà cụ thể trong bài toán này là $\alpha = 2$. Vì vậy ta sử dụng kĩ thuật đặt ẩn phụ để quy về việc so sánh các nghiệm của một phương trình bậc hai với số $0$.

Trước tiên ta đặt $t = x - 2$ hay $x = t + 2$. Thay vào $y' = (m^2 - 1)x^2 + 2(m - 1)x - 2$ ta thu được một tam thức bậc hai (theo $t$) như sau:

$$g(t) = (m^2 - 1)t^2 + (4m^2 + 2m - 6)t + 4m^2 + 4m - 10.$$

Hàm số nghịch biến trên khoảng $(-\infty; 2) \Leftrightarrow y' \le 0,\; \forall x \in (-\infty; 2) \Leftrightarrow g(t) \le 0,\; \forall t \in (-\infty; 0)$.

Điều này sẽ tương đương với:

$$\begin{cases} a < 0 \\ \Delta \le 0 \end{cases} \quad \text{hoặc} \quad \begin{cases} a < 0 \\ \Delta > 0 \\ S > 0 \\ P \ge 0 \end{cases}$$

$$\Leftrightarrow \begin{cases} m^2 - 1 < 0 \\ 3m^2 - 2m - 1 \le 0 \end{cases} \quad \text{hoặc} \quad \begin{cases} m^2 - 1 < 0 \\ 3m^2 - 2m - 1 > 0 \\ -\dfrac{4m^2 + 2m - 6}{m^2 - 1} > 0 \\ \dfrac{4m^2 + 4m - 10}{m^2 - 1} \ge 0. \end{cases}$$

Giải hai hệ bất phương trình này ta tìm được nghiệm $-\dfrac{1}{3} \le m < 1$.

Tổng hợp hai trường hợp trên ta đi đến kết luận: Với $-\dfrac{1}{3} \le m \le 1$ hàm số đã cho nghịch biến trên $(-\infty; 2)$.

---

### Bài toán 5
Tìm $m$ để hàm số $y = x^3 + 3x^2 + mx + m^2 - m^3$ chỉ nghịch biến trên một đoạn có độ dài bằng $1$.

Mới đọc qua đề toán này, có lẽ nhiều em học sinh sẽ "ngỡ ngàng" vì yêu cầu có vẻ "lạ lẫm". Tuy nhiên, chịu khó quan sát một chút các em sẽ nhận ra rằng: hàm số chỉ nghịch biến trên một đoạn có độ dài bằng $1$ có nghĩa là nghịch biến trên đoạn $[x_1, x_2]$ sao cho $l = |x_1 - x_2| = 1$ (với $x_1, x_2$ là nghiệm phân biệt của phương trình $y' = 0$).

Bây giờ chúng ta bắt đầu giải bài toán này:
- Tập xác định: $D = \mathbb{R}$.
- Đạo hàm $y' = 3x^2 + 6x + m$. Ta có: $\Delta' = 9 - 3m$.
- Nếu $m \ge 3$ thì $y' \ge 0,\; \forall x \in \mathbb{R}$. Điều này dẫn đến hàm số đã cho đồng biến trên $\mathbb{R}$. Như vậy không thỏa mãn yêu cầu bài toán.
- Nếu $m < 3$ thì $\Delta' > 0$. PT $y' = 0$ có hai nghiệm phân biệt $x_1, x_2$ ($x_1 < x_2$).

Hàm số chỉ nghịch biến trên một đoạn có độ dài bằng $1 \Leftrightarrow$ hàm số nghịch biến trên đoạn $[x_1; x_2]$ với $|x_1 - x_2| = 1$.

Hệ thức này đã gợi ý chúng ta sử dụng định lý Viète.

Thật vậy, $|x_1 - x_2| = 1 \Leftrightarrow (x_1 - x_2)^2 = 1$

$$\Leftrightarrow (x_1 + x_2)^2 - 4x_1x_2 = 1 \Leftrightarrow (-2)^2 - 4 \cdot \frac{m}{3} = 1 \Leftrightarrow m = \frac{9}{4}.$$

*Nếu không sử dụng định lý Viète thì các em học sinh có thể làm như sau:*

PT $y' = 0$ có hai nghiệm phân biệt là $x_1 = \dfrac{-3 - \sqrt{9 - 3m}}{3};\; x_2 = \dfrac{-3 + \sqrt{9 - 3m}}{3}$.

Khi đó:

$$|x_1 - x_2| = 1 \Leftrightarrow \left|\frac{-3 - \sqrt{9 - 3m}}{3} - \frac{-3 + \sqrt{9 - 3m}}{3}\right| = 1$$

$$\Leftrightarrow \left|\frac{2(\sqrt{9 - 3m})}{3}\right| = 1 \Leftrightarrow \sqrt{9 - 3m} = \frac{3}{2} \Leftrightarrow m = \frac{9}{4}.$$

---

### Bài toán 6
Tìm $m$ để hàm số: $y = x^4 - 2mx^2 - 3m + 1$ đồng biến trên khoảng $(1; 2)$.

Đối với hàm trùng phương bao giờ cũng dễ dàng tìm được nghiệm cụ thể của phương trình $y' = 0$. Vì vậy ta hãy tìm ra các nghiệm của nó rồi lập luận để đi đến được yêu cầu bài toán.
- Tập xác định: $D = \mathbb{R}$.
- Đạo hàm $y' = 4x^3 - 4mx = 4x(x^2 - m)$.
- Nếu $m \le 0$ thì $y' \ge 0,\; \forall x \in (0; +\infty)$. Tức là hàm số luôn đồng biến trên $(0; +\infty)$ nên nó luôn đồng biến trên khoảng $(1; 2)$.
- Nếu $m > 0$ thì phương trình $y' = 0$ sẽ có $3$ nghiệm phân biệt là: $-\sqrt{m}, 0, \sqrt{m}$.

Hàm số đồng biến trên đoạn $(1; 2) \Leftrightarrow \sqrt{m} \le 1 \Leftrightarrow m \le 1$.

Tương tự như **bài 3**, chúng ta có một hướng giải quyết khác cho bài toán này là phương pháp hàm số.

Ta lập luận như sau: Hàm số đồng biến trên $(1; 2) \Leftrightarrow y' \ge 0,\; \forall x \in (1; 2) \Leftrightarrow y' \ge 0,\; \forall x \in [1; 2]$ (do $y'(x)$ liên tục tại $x = 1, x = 2$)

$$\Leftrightarrow 4x^3 - 4mx \ge 0,\; \forall x \in [1; 2] \Leftrightarrow m \le x^2,\; \forall x \in [1; 2] \Leftrightarrow m \le \min_{x \in [1; 2]} (x^2) = 1.$$

*Các em có nhận ra rằng sử dụng phương pháp hàm số để giải quyết bài toán này rất là hấp dẫn phải không? Nó vừa ngắn gọn, vừa gần gũi với những vấn đề mà các em đang học ở năm cuối cấp.*

---

## III. Bài tập đề nghị

1. Tìm $m$ để hàm số $y = \dfrac{m - 1}{3}x^3 + mx^2 + (3m - 2)x + m^3 - 3m^2 - 7m + 9$ đồng biến trên $\mathbb{R}$.
2. Tìm $m$ để hàm số $y = \dfrac{2}{3}x^3 + (m + 1)x^2 + (m^2 + 4m + 3)x - m^2 + 1$ đồng biến trên $[1; +\infty)$.
3. Tìm $m$ để hàm số $y = x^3 + 3x^2 + (m + 1)x + m^3 + 3m^2 - m - 11$ nghịch biến trên $(-1; 1)$.
4. Tìm $m$ để hàm số $y = \dfrac{1}{3}x^3 + \dfrac{1}{2}(\sin t - \cos t)x^2 - \left(\dfrac{3}{4}\sin t\right)x + 2015$ luôn đồng biến trên $\mathbb{R}$.
5. Cho hàm số: $y = -x^4 + 2mx^2 - m^2$. Tìm $m$ để:
   a) Hàm số nghịch biến trên $(1; +\infty)$;
   b) Hàm số nghịch biến trên $(-1; 0),\; (2; 3)$.
