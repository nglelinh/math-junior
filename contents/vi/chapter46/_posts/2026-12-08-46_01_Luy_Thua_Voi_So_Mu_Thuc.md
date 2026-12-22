---
layout: post
title: "Luỹ thừa với số mũ thực"
chapter: '46'
order: 1
lang: vi
categories:
- chapter46
lesson_type: required
excerpt: "Mở rộng khái niệm luỹ thừa sang số mũ nguyên âm, số mũ hữu tỉ (căn bậc n) và số mũ thực, cùng các tính chất phép tính."
---

Ở cấp THCS ta đã biết $2^3 = 8$ là tích của ba thừa số $2$. Nhưng $2^{-3}$, $2^{1/2}$ hay $2^{\sqrt{2}}$ có nghĩa là gì khi số mũ không còn đếm được bằng ngón tay? Bằng cách mở rộng từng bước từ số mũ nguyên âm $\to$ số mũ hữu tỉ (căn bậc $n$) $\to$ giới hạn dãy số hữu tỉ, toán học định nghĩa nhất quán luỹ thừa $a^\alpha$ cho **mọi số mũ thực $\alpha \in \mathbb{R}$** mà vẫn giữ nguyên toàn bộ các quy tắc nhân, chia, luỹ thừa tầng.

<div class="textbook-objectives" markdown="1">

**Mục tiêu học tập.** Sau bài học này, học sinh có thể:

- nắm được cách mở rộng định nghĩa luỹ thừa từ số mũ nguyên sang số mũ **hữu tỉ** ($a^{\frac{m}{n}} = \sqrt[n]{a^m}$) và số mũ **thực** ($a^\alpha$);
- xác định chính xác **điều kiện của cơ số $a$** ứng với từng loại số mũ (nguyên dương, nguyên âm, hữu tỉ, thực);
- vận dụng thành thạo các tính chất phép tính luỹ thừa để tính giá trị và rút gọn biểu thức chứa căn thức, số mũ vô tỉ;
- áp dụng luỹ thừa số mũ thực vào bài toán lãi kép liên tục và phân rã phóng xạ.

</div>

## Bài toán mở đầu

Trong phòng thí nghiệm vật lí hạt nhân, một mẫu đồng vị phóng xạ Carbon-14 có chu kì bán rã $T = 5\,730$ năm: cứ sau $5\,730$ năm, khối lượng chất phóng xạ giảm đi một nửa (tức là nhân với $\left(\dfrac{1}{2}\right)^1$). Sau $2$ chu kì ($11\,460$ năm), khối lượng còn lại nhân với $\left(\dfrac{1}{2}\right)^2 = \dfrac{1}{4}$.

Nhưng các nhà khảo cổ học đâu có may mắn chỉ đào được những cổ vật có tuổi đời tròn trĩnh là bội của $5\,730$ năm! Nếu một mảnh gỗ cổ có tuổi đời $2\,865$ năm (nửa chu kì) hoặc $10\,000$ năm (một số thập phân lẻ $\dfrac{10\,000}{5\,730}$ chu kì), công thức $m(t) = m_0 \cdot \left(\dfrac{1}{2}\right)^{t/T}$ đòi hỏi ta phải tính được luỹ thừa với số mũ **phân số** và thậm chí là số **vô tỉ**.

**Câu hỏi:** Làm sao định nghĩa được $a^{\frac{1}{2}}$, $a^{-\frac{3}{4}}$ hay $a^{\sqrt{2}}$ sao cho quy tắc cộng số mũ $a^\alpha \cdot a^\beta = a^{\alpha + \beta}$ vẫn luôn đúng, và tại sao khi số mũ không nguyên ta lại bắt buộc cơ số $a$ phải dương?

## Trực giác và Khám phá

Bí quyết mở rộng khái niệm luỹ thừa từ $\mathbb{N}^*$ lên toàn bộ trục số thực $\mathbb{R}$ là nguyên tắc **bảo toàn quy tắc**: mọi định nghĩa mới đều phải khớp với quy tắc $a^m \cdot a^n = a^{m + n}$ và $(a^m)^n = a^{mn}$.

1. **Từ nguyên dương xuống $0$ và nguyên âm:** Muốn $a^n \cdot a^0 = a^{n + 0} = a^n$ thì bắt buộc $a^0 = 1$ (với $a \neq 0$). Muốn $a^n \cdot a^{-n} = a^{n - n} = a^0 = 1$ thì bắt buộc $a^{-n} = \dfrac{1}{a^n}$.
2. **Từ số nguyên sang số hữu tỉ $\dfrac{m}{n}$:** Muốn $\left(a^{\frac{1}{n}}\right)^n = a^{\frac{1}{n} \cdot n} = a^1 = a$, thì $a^{\frac{1}{n}}$ chính là số mà luỹ thừa bậc $n$ lên bằng $a$ — tức là **căn bậc $n$** của $a$: $\sqrt[n]{a}$. Tổng quát, $a^{\frac{m}{n}} = \sqrt[n]{a^m}$.
3. **Tại sao phải cần $a > 0$ khi số mũ không nguyên?** Nếu cho phép cơ số âm, ta sẽ gặp ngay mâu thuẫn: $(-8)^{\frac{1}{3}} = \sqrt[3]{-8} = -2$, nhưng viết $\dfrac{1}{3} = \dfrac{2}{6}$ lại cho $(-8)^{\frac{2}{6}} = \sqrt[6]{(-8)^2} = \sqrt[6]{64} = +2$! Vì $-2 \neq 2$, toán học **chỉ xét luỹ thừa số mũ hữu tỉ không nguyên và số mũ thực với cơ số $a > 0$**.
4. **Từ hữu tỉ sang số vô tỉ $\alpha$ (như $\sqrt{2} = 1{,}414213\dots$):** Ta kẹp $\sqrt{2}$ bằng dãy số hữu tỉ ngày càng chính xác: $1{,}4;\; 1{,}41;\; 1{,}414;\; 1{,}4142\dots$ Khi đó $2^{1{,}4}, 2^{1{,}41}, 2^{1{,}414}, \dots$ hội tụ về một con số duy nhất gọi là $2^{\sqrt{2}}$.

## Định nghĩa và Kết quả chính

<div class="textbook-definition" markdown="1">
**Định nghĩa 1 (Luỹ thừa với số mũ nguyên, hữu tỉ và thực).**
- **Số mũ $0$ và nguyên âm** ($a \neq 0$, $n \in \mathbb{N}^*$):
  $$a^0 = 1, \qquad a^{-n} = \dfrac{1}{a^n}.$$
- **Căn bậc $n$** ($n \in \mathbb{N}^*, n \ge 2$): Số $b$ là căn bậc $n$ của $a$ nếu $b^n = a$. Với $a > 0$, có duy nhất một căn bậc $n$ dương, kí hiệu $\sqrt[n]{a}$.
- **Số mũ hữu tỉ** ($a > 0$, $r = \dfrac{m}{n}$ với $m \in \mathbb{Z}, n \in \mathbb{N}^*, n \ge 2$):
  $$a^{\frac{m}{n}} = \sqrt[n]{a^m}.$$
- **Số mũ thực $\alpha \in \mathbb{R}$** ($a > 0$): Nếu $(r_n)$ là dãy số hữu tỉ có giới hạn $\lim_{n \to \infty} r_n = \alpha$ thì $a^\alpha = \lim_{n \to \infty} a^{r_n}$.
</div>

<div class="textbook-theorem" markdown="1">
**Tính chất 1 (Các quy tắc tính luỹ thừa với số mũ thực).**
Với $a > 0, b > 0$ và mọi $\alpha, \beta \in \mathbb{R}$:

1. $a^\alpha \cdot a^\beta = a^{\alpha + \beta}$; $\qquad \dfrac{a^\alpha}{a^\beta} = a^{\alpha - \beta}$.
2. $(a^\alpha)^\beta = a^{\alpha\beta}$.
3. $(ab)^\alpha = a^\alpha \cdot b^\alpha$; $\qquad \left(\dfrac{a}{b}\right)^\alpha = \dfrac{a^\alpha}{b^\alpha}$.
4. **Tính chất so sánh:**
   - Nếu $a > 1$ thì $a^\alpha > a^\beta \iff \alpha > \beta$.
   - Nếu $0 < a < 1$ thì $a^\alpha > a^\beta \iff \alpha < \beta$.
</div>

<div class="content-box warning-box textbook-block" markdown="1">
**Lỗi sai thường gặp.**

- **Nhầm điều kiện cơ số theo loại số mũ:**
  - Hàm $y = x^{-3}$ (số mũ nguyên âm): điều kiện là $x \neq 0$ (cơ số âm vẫn tính được, ví dụ $(-2)^{-3} = -\dfrac{1}{8}$).
  - Hàm $y = x^{\frac{1}{3}}$ hoặc $y = x^{\pi}$ (số mũ không nguyên): điều kiện bắt buộc là **$x > 0$**, không được lấy $x \le 0$!
- **Nhầm dấu trừ ở số mũ thành dấu trừ của giá trị:** $2^{-3} = \dfrac{1}{2^3} = \dfrac{1}{8} > 0$, tuyệt đối **không** bằng $-8$ hay $-\dfrac{1}{8}$.
- **Nhầm $(a + b)^\alpha$ với $a^\alpha + b^\alpha$:** Luỹ thừa chỉ phân phối qua phép **nhân và chia**, không phân phối qua phép cộng (ví dụ $(9 + 16)^{1/2} = 5 \neq 3 + 4 = 7$).
</div>

## Ví dụ minh họa và Tính toán

<div class="textbook-example" markdown="1">
**Ví dụ 1 (Tính giá trị luỹ thừa số mũ hữu tỉ và âm).** Tính giá trị các biểu thức sau:
a) $27^{\frac{2}{3}}$; $\quad$ b) $\left(\dfrac{1}{16}\right)^{-0{,}75}$; $\quad$ c) $P = 81^{0{,}75} - \left(\dfrac{1}{3}\right)^{-2} + \left(\dfrac{1}{32}\right)^{-\frac{3}{5}}$.

**Lời giải.**
- a) $27^{\frac{2}{3}} = \left(3^3\right)^{\frac{2}{3}} = 3^{3 \cdot \frac{2}{3}} = 3^2 = 9$.
- b) $\left(\dfrac{1}{16}\right)^{-0{,}75} = \left(2^{-4}\right)^{-\frac{3}{4}} = 2^{(-4)\cdot\left(-\frac{3}{4}\right)} = 2^3 = 8$.
- c) Đưa về các luỹ thừa cơ số $3$ và $2$:
  $$81^{0{,}75} = (3^4)^{\frac{3}{4}} = 3^3 = 27; \qquad \left(\dfrac{1}{3}\right)^{-2} = 3^2 = 9; \qquad \left(\dfrac{1}{32}\right)^{-\frac{3}{5}} = (2^{-5})^{-\frac{3}{5}} = 2^3 = 8.$$
  Vậy $P = 27 - 9 + 8 = 26$.
</div>

<div class="textbook-example" markdown="1">
**Ví dụ 2 (Rút gọn biểu thức chứa căn và số mũ thực).** Cho $a > 0$. Rút gọn biểu thức:

$$A = \dfrac{a^{\frac{1}{3}} \cdot \sqrt{a}}{a^{-\frac{1}{6}}}.$$

**Lời giải.**
Đổi $\sqrt{a} = a^{\frac{1}{2}}$ rồi áp dụng quy tắc nhân, chia cùng cơ số $a > 0$:

$$A = \dfrac{a^{\frac{1}{3} + \frac{1}{2}}}{a^{-\frac{1}{6}}} = \dfrac{a^{\frac{5}{6}}}{a^{-\frac{1}{6}}} = a^{\frac{5}{6} - \left(-\frac{1}{6}\right)} = a^{\frac{6}{6}} = a.$$
</div>

<div class="textbook-example" markdown="1">
**Ví dụ 3 (Tính giá trị biểu thức đối xứng không cần tìm $a$).** Cho số thực $a > 0$ thỏa mãn $a + a^{-1} = 7$. Hãy tính giá trị của $S = a^{\frac{1}{2}} + a^{-\frac{1}{2}}$.

**Lời giải.**
Vì $a > 0$ nên $S = a^{\frac{1}{2}} + a^{-\frac{1}{2}} > 0$. Bình phương hai vế của $S$:

$$S^2 = \left(a^{\frac{1}{2}} + a^{-\frac{1}{2}}\right)^2 = \left(a^{\frac{1}{2}}\right)^2 + 2 \cdot a^{\frac{1}{2}} \cdot a^{-\frac{1}{2}} + \left(a^{-\frac{1}{2}}\right)^2 = a + 2a^0 + a^{-1} = (a + a^{-1}) + 2.$$

Thay $a + a^{-1} = 7$ vào ta được $S^2 = 7 + 2 = 9$. Vì $S > 0$ nên $S = 3$.
</div>

## Ứng dụng

1. **Tính lãi kép trong tài chính:** Nếu gửi tiết kiệm số vốn ban đầu $P = 100$ triệu đồng với lãi suất $r = 6\%$/năm theo thể thức lãi kép (lãi nhập vốn sau mỗi năm), số tiền thu được sau $t$ năm là $A(t) = P(1 + r)^t$. Sau $5$ năm, số tiền nhận được là:
   $$A(5) = 100 \cdot (1{,}06)^5 \approx 133{,}82\text{ triệu đồng}.$$
   Công thức vẫn áp dụng được ngay cả khi $t$ là số thập phân (ví dụ $t = 2{,}5$ năm).
2. **Định tuổi cổ vật bằng Carbon-14:** Với chu kì bán rã $T = 5\,730$ năm, tỉ lệ phần trăm Carbon-14 còn lại sau $t = 2\,865$ năm (nửa chu kì) là:
   $$\left(\dfrac{1}{2}\right)^{\frac{2865}{5730}} = \left(\dfrac{1}{2}\right)^{\frac{1}{2}} = \dfrac{1}{\sqrt{2}} \approx 0{,}7071 \approx 70{,}71\%.$$

## Bài tập và mở rộng

### Bậc 1: Tính toán cơ bản

![Minh họa biến đổi lũy thừa số mũ âm và phân số về cùng cơ số]({{ site.baseurl }}/public/images/chapter46/ex_46_01_power_rules.svg)

1. Tính giá trị biểu thức: $M = \left(\dfrac{1}{27}\right)^{-\frac{2}{3}} + 64^{\frac{1}{2}} - 2026^0$.

<details markdown="1">
<summary>Đáp án</summary>

$\left(\dfrac{1}{27}\right)^{-\frac{2}{3}} = (3^{-3})^{-\frac{2}{3}} = 3^2 = 9$; $\;64^{\frac{1}{2}} = \sqrt{64} = 8$; $\;2026^0 = 1$.
Vậy $M = 9 + 8 - 1 = 16$.

</details>

2. Viết biểu thức $B = \dfrac{a^{\frac{3}{4}} \cdot \sqrt[4]{a^3}}{\sqrt{a}}$ ($a > 0$) dưới dạng một luỹ thừa của $a$.

<details markdown="1">
<summary>Đáp án</summary>

$$B = \dfrac{a^{\frac{3}{4}} \cdot a^{\frac{3}{4}}}{a^{\frac{1}{2}}} = a^{\frac{3}{4} + \frac{3}{4} - \frac{1}{2}} = a^{\frac{3}{2} - \frac{1}{2}} = a^1 = a.$$

</details>

### Bậc 2: Hiểu khái niệm

![Minh họa 3 tầng điều kiện xác định của hàm lũy thừa]({{ site.baseurl }}/public/images/chapter46/ex_46_01_power_domain.svg)

3. Tìm tập xác định (điều kiện của $x$) cho các biểu thức sau:
   a) $(x - 2)^{-3}$ $\qquad$ b) $(x - 2)^{\frac{1}{3}}$ $\qquad$ c) $(x^2 - 4)^{\sqrt{2}}$

<details markdown="1">
<summary>Đáp án</summary>

- a) Số mũ $-3$ nguyên âm nên điều kiện là $x - 2 \neq 0 \iff x \neq 2$.
- b) Số mũ $\dfrac{1}{3}$ không nguyên nên điều kiện là $x - 2 > 0 \iff x > 2$.
- c) Số mũ $\sqrt{2}$ vô tỉ nên điều kiện là $x^2 - 4 > 0 \iff x < -2$ hoặc $x > 2$.

</details>

4. Không dùng máy tính, hãy so sánh hai số trong mỗi cặp sau:
   a) $3^{\sqrt{5}}$ và $3^2$ $\qquad$ b) $\left(\dfrac{1}{2}\right)^{\pi}$ và $\left(\dfrac{1}{2}\right)^{3}$

<details markdown="1">
<summary>Đáp án</summary>

- a) Cơ số $3 > 1$ và $\sqrt{5} > \sqrt{4} = 2$ nên $3^{\sqrt{5}} > 3^2$.
- b) Cơ số $0 < \dfrac{1}{2} < 1$ và $\pi \approx 3{,}14 > 3$ nên đổi chiều: $\left(\dfrac{1}{2}\right)^{\pi} < \left(\dfrac{1}{2}\right)^3$.

</details>

### Bậc 3: Phân tích và Chứng minh

5. Cho $a > 0, b > 0$ và $a \neq b$. Rút gọn biểu thức:
   $$K = \dfrac{a^{\frac{3}{4}} - b^{\frac{3}{4}}}{a^{\frac{1}{4}} - b^{\frac{1}{4}}} - (ab)^{\frac{1}{4}}.$$

<details markdown="1">
<summary>Đáp án</summary>

Đặt $u = a^{\frac{1}{4}}, v = b^{\frac{1}{4}}$ ($u \neq v$). Dùng hằng đẳng thức $u^3 - v^3 = (u - v)(u^2 + uv + v^2)$:
$$\dfrac{u^3 - v^3}{u - v} - uv = (u^2 + uv + v^2) - uv = u^2 + v^2 = a^{\frac{1}{2}} + b^{\frac{1}{2}} = \sqrt{a} + \sqrt{b}.$$

</details>

6. So sánh hai số thực dương $m$ và $n$ biết rằng $(0{,}8)^m < (0{,}8)^n$, rồi từ đó tìm điều kiện của $x$ để $\left(\dfrac{2}{3}\right)^{2x - 1} \ge \left(\dfrac{2}{3}\right)^{x + 3}$.

<details markdown="1">
<summary>Đáp án</summary>

- Vì cơ số $0 < 0{,}8 < 1$, từ $(0{,}8)^m < (0{,}8)^n$ suy ra $m > n$.
- Tương tự, vì $0 < \dfrac{2}{3} < 1$, bất đẳng thức $\left(\dfrac{2}{3}\right)^{2x - 1} \ge \left(\dfrac{2}{3}\right)^{x + 3}$ tương đương với $2x - 1 \le x + 3 \iff x \le 4$.

</details>

### Bậc 4: So sánh và Tư duy phản biện

7. Bạn An viết: $\sqrt[6]{(-2)^2} = (-2)^{\frac{2}{6}} = (-2)^{\frac{1}{3}} = \sqrt[3]{-2}$. Hãy chỉ ra chính xác dấu "$=$" nào trong chuỗi biến đổi trên bị sai và giải thích vì sao không thể viết $a^{\frac{m}{n}} = \sqrt[n]{a^m}$ khi $a < 0$.

<details markdown="1">
<summary>Đáp án</summary>

Dấu "$=$" đầu tiên $\sqrt[6]{(-2)^2} = (-2)^{\frac{2}{6}}$ là **sai**, vì vế trái bằng $\sqrt[6]{4} > 0$ còn vế phải viết dưới dạng luỹ thừa số mũ hữu tỉ với **cơ số âm** $(-2 < 0)$ là biểu thức **không xác định** (vi phạm điều kiện $a > 0$). Nếu không đặt điều kiện $a > 0$, hai phân số bằng nhau $\dfrac{2}{6} = \dfrac{1}{3}$ sẽ cho hai kết quả trái dấu nhau ($+2^{\frac{1}{3}}$ và $-2^{\frac{1}{3}}$).

</details>

8. Hai biểu thức $f(x) = \sqrt[3]{x}$ và $g(x) = x^{\frac{1}{3}}$ có hoàn toàn giống nhau về tập xác định không? Giải thích sự khác biệt giữa kí hiệu căn bậc ba và kí hiệu luỹ thừa mũ hữu tỉ $\dfrac{1}{3}$ theo quy ước SGK.

<details markdown="1">
<summary>Đáp án</summary>

**Không hoàn toàn giống nhau** về tập xác định theo quy ước SGK:
- Căn bậc lẻ $\sqrt[3]{x}$ xác định với **mọi $x \in \mathbb{R}$** (ví dụ $\sqrt[3]{-8} = -2$).
- Luỹ thừa số mũ hữu tỉ $x^{\frac{1}{3}}$ chỉ định nghĩa khi **$x > 0$** (tránh mâu thuẫn khi rút gọn phân số trên số mũ). Hai biểu thức chỉ bằng nhau trên khoảng $(0; +\infty)$.

</details>

### Bậc 5: Khám phá mở rộng

9. Xét biểu thức $\left(1 + \dfrac{1}{n}\right)^n$ khi $n$ nhận các giá trị nguyên dương ngày càng lớn ($n = 10, 100, 1000, \dots$). Giá trị này tiến gần đến hằng số nổi tiếng nào trong toán học (số $e \approx 2{,}71828\dots$)? Điều này có ý nghĩa gì nếu ngân hàng trả lãi suất $100\%$/năm và chia nhỏ kì nhập lãi thành từng ngày, từng giây?

10. Trong hai số $2^{100}$ và $3^{60}$, số nào lớn hơn? Hãy thử dùng quy tắc luỹ thừa tầng $(a^m)^n = a^{mn}$ để so sánh mà không cần máy tính!

**Luyện tập thêm.**

**Bài tập 1 (Nhận biết).** Tính giá trị biểu thức: $P = 8^{\frac{1}{3}} + 16^{-\frac{1}{2}}$.

<details markdown="1">
<summary>Đáp án</summary>

$8^{\frac{1}{3}} = 2$; $\;16^{-\frac{1}{2}} = \dfrac{1}{\sqrt{16}} = \dfrac{1}{4}$. Vậy $P = 2 + \dfrac{1}{4} = \dfrac{9}{4}$.

</details>

**Bài tập 2 (Thông hiểu).** Viết biểu thức $\sqrt{a \sqrt[3]{a}}$ ($a > 0$) dưới dạng luỹ thừa với số mũ hữu tỉ.

<details markdown="1">
<summary>Đáp án</summary>

$\sqrt{a \cdot a^{1/3}} = \sqrt{a^{4/3}} = \left(a^{4/3}\right)^{1/2} = a^{2/3}$.

</details>

**Bài tập 3 (Vận dụng).** Rút gọn biểu thức ($a > 0$): $Q = \dfrac{a^{\sqrt{3}+1} \cdot a^{2-\sqrt{3}}}{\left(a^{\sqrt{2}-1}\right)^{\sqrt{2}+1}}$.

<details markdown="1">
<summary>Đáp án</summary>

Tử số: $a^{(\sqrt{3}+1) + (2-\sqrt{3})} = a^3$.
Mẫu số: $a^{(\sqrt{2}-1)(\sqrt{2}+1)} = a^{2-1} = a^1 = a$.
Vậy $Q = \dfrac{a^3}{a} = a^2$.

</details>

## Tóm tắt

<div class="content-box summary-box textbook-block" markdown="1">

- $a^0 = 1$, $a^{-n} = \dfrac{1}{a^n}$ ($a \neq 0$); $\;a^{\frac{m}{n}} = \sqrt[n]{a^m}$ ($a > 0$).
- Khi số mũ **không nguyên** (hữu tỉ hoặc thực), cơ số bắt buộc phải **dương ($a > 0$)**.
- Luỹ thừa với số mũ thực giữ nguyên $5$ quy tắc cộng, trừ, nhân số mũ và phép so sánh cùng chiều khi $a > 1$, đổi chiều khi $0 < a < 1$.

</div>
