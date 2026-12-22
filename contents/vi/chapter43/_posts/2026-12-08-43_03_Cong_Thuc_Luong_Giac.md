---
layout: post
title: "Công thức lượng giác"
chapter: '43'
order: 3
lang: vi
categories:
- chapter43
lesson_type: required
excerpt: "Công thức cộng, công thức nhân đôi, công thức hạ bậc, biến đổi tích thành tổng và tổng thành tích."
---

Làm sao tính chính xác $\cos 15^\circ$ không dùng máy tính? Tách $15^\circ = 45^\circ - 30^\circ$! Nhờ **công thức cộng**, từ ba góc quen thuộc $30^\circ, 45^\circ, 60^\circ$ ta tính được giá trị lượng giác của hàng loạt góc khác, đồng thời suy ra toàn bộ hệ thống **công thức nhân đôi**, **hạ bậc** và **biến đổi tích – tổng** dùng xuyên suốt lớp 11–12.

<div class="textbook-objectives" markdown="1">

**Mục tiêu học tập.** Sau bài học này, học sinh có thể:

- ghi nhớ và áp dụng **công thức cộng** ($\sin(a \pm b), \cos(a \pm b), \tan(a \pm b)$);
- suy ra và sử dụng **công thức nhân đôi** và **công thức hạ bậc**;
- thực hiện biến đổi **tích thành tổng** và **tổng thành tích** để rút gọn biểu thức, tính giá trị và giải phương trình.

</div>

## Bài toán mở đầu

Trong đồ họa máy tính, giả sử một điểm $P$ đang nằm ở góc $\alpha$ trên đường tròn đơn vị (tọa độ $(\cos\alpha; \sin\alpha)$). Khi ta xoay điểm $P$ thêm một góc $\beta$ ngược chiều kim đồng hồ đến góc $\alpha + \beta$, tọa độ mới của $P$ là $(\cos(\alpha + \beta); \sin(\alpha + \beta))$. Rõ ràng $\cos(\alpha + \beta)$ **không** bằng $\cos\alpha + \cos\beta$ (chẳng hạn $\cos(60^\circ + 30^\circ) = \cos 90^\circ = 0$, trong khi $\cos 60^\circ + \cos 30^\circ = \dfrac{1 + \sqrt{3}}{2} \neq 0$).

**Câu hỏi:** Tọa độ của điểm sau khi quay thêm góc $\beta$ phụ thuộc vào $\sin, \cos$ của $\alpha$ và $\beta$ theo công thức nào, và tại sao từ một bộ công thức cộng đó lại sinh ra được cả công thức nhân đôi, hạ bậc lẫn biến đổi tổng – tích?

## Trực giác và Khám phá

Toàn bộ "rừng" công thức lượng giác thực chất đều mọc lên từ **một gốc duy nhất** là công thức cộng — bạn không cần học vẹt rời rạc hàng chục công thức:

- **Từ công thức cộng ra công thức nhân đôi:** Chỉ cần cho $b = a$ vào $\sin(a + b)$, $\cos(a + b)$ và $\tan(a + b)$, ta lập tức thu được $\sin 2a$, $\cos 2a$ và $\tan 2a$.
- **Từ nhân đôi ra hạ bậc:** Viết ngược công thức $\cos 2a = 2\cos^2 a - 1 = 1 - 2\sin^2 a$ để rút $\cos^2 a$ và $\sin^2 a$ theo $\cos 2a$. Phép biến đổi này cực kì quan trọng vì nó biến bình phương bậc hai (khó lấy nguyên hàm/tích phân ở lớp 12) thành biểu thức bậc nhất!
- **Từ cộng và trừ ra tích – tổng:** Cộng vế theo vế hai công thức $\cos(a - b)$ và $\cos(a + b)$, phần $\sin a\sin b$ tự triệt tiêu, còn lại ngay công thức tích $\cos a\cos b$. Đặt $u = a + b$ và $v = a - b$ thì đọc ngược lại thành công thức tổng thành tích!

## Định nghĩa và Kết quả chính

<div class="textbook-theorem" markdown="1">
**Định lí 1 (Công thức cộng).** Với mọi góc $a, b$ (mà các biểu thức đều có nghĩa):

$$\cos(a - b) = \cos a\cos b + \sin a\sin b, \qquad \cos(a + b) = \cos a\cos b - \sin a\sin b.$$
$$\sin(a + b) = \sin a\cos b + \cos a\sin b, \qquad \sin(a - b) = \sin a\cos b - \cos a\sin b.$$
$$\tan(a + b) = \dfrac{\tan a + \tan b}{1 - \tan a\tan b}, \qquad \tan(a - b) = \dfrac{\tan a - \tan b}{1 + \tan a\tan b}.$$
</div>

*(Mẹo nhớ: "Sin thì sin cos, cos sin; Cos thì cos cos, sin sin dấu trừ!")*

<div class="textbook-theorem" markdown="1">
**Định lí 2 (Công thức nhân đôi và công thức hạ bậc).** Cho $b = a$ vào công thức cộng, ta thu được:

- **Công thức nhân đôi:**
  $$\sin 2a = 2\sin a\cos a, \qquad \tan 2a = \dfrac{2\tan a}{1 - \tan^2 a},$$
  $$\cos 2a = \cos^2 a - \sin^2 a = 2\cos^2 a - 1 = 1 - 2\sin^2 a.$$
- **Công thức hạ bậc:**
  $$\cos^2 a = \dfrac{1 + \cos 2a}{2}, \qquad \sin^2 a = \dfrac{1 - \cos 2a}{2}, \qquad \tan^2 a = \dfrac{1 - \cos 2a}{1 + \cos 2a}.$$
</div>

<div class="textbook-theorem" markdown="1">
**Định lí 3 (Công thức biến đổi tích thành tổng và tổng thành tích).**

- **Biến đổi tích thành tổng:**
  $$\cos a\cos b = \dfrac{1}{2}\bigl[\cos(a - b) + \cos(a + b)\bigr],$$
  $$\sin a\sin b = \dfrac{1}{2}\bigl[\cos(a - b) - \cos(a + b)\bigr],$$
  $$\sin a\cos b = \dfrac{1}{2}\bigl[\sin(a + b) + \sin(a - b)\bigr].$$
- **Biến đổi tổng thành tích:**
  $$\cos u + \cos v = 2\cos\dfrac{u + v}{2}\cos\dfrac{u - v}{2}, \qquad \cos u - \cos v = -2\sin\dfrac{u + v}{2}\sin\dfrac{u - v}{2},$$
  $$\sin u + \sin v = 2\sin\dfrac{u + v}{2}\cos\dfrac{u - v}{2}, \qquad \sin u - \sin v = 2\cos\dfrac{u + v}{2}\sin\dfrac{u - v}{2}.$$
</div>

<div class="content-box warning-box textbook-block" markdown="1">
**Lưu ý về lỗi sai thường gặp.**

- **Ngộ nhận tính tuyến tính:** $\sin(a + b) \neq \sin a + \sin b$ và $\sin 2a \neq 2\sin a$.
- **Quên dấu trừ ở công thức $\cos u - \cos v$:** Công thức đúng là $\cos u - \cos v = \mathbf{-2}\sin\dfrac{u + v}{2}\sin\dfrac{u - v}{2}$ (rất hay quên dấu âm phía trước!).
- **Nhầm dấu $\sin a\sin b$ trong tích thành tổng:** Với $\sin a\sin b$, phần trong ngoặc là $\cos(a - b) - \cos(a + b)$ (hiệu trước, tổng sau!), khác với $\cos a\cos b$ là dấu cộng.
</div>

## Ví dụ minh họa và Tính toán

<div class="textbook-example" markdown="1">
**Ví dụ 1 (Tính giá trị góc không đặc biệt bằng công thức cộng).** Tính $\cos 15^\circ$ và $\tan 75^\circ$.

- Tách $15^\circ = 45^\circ - 30^\circ$:
  $$\cos 15^\circ = \cos(45^\circ - 30^\circ) = \cos 45^\circ\cos 30^\circ + \sin 45^\circ\sin 30^\circ = \dfrac{\sqrt{2}}{2}\cdot\dfrac{\sqrt{3}}{2} + \dfrac{\sqrt{2}}{2}\cdot\dfrac{1}{2} = \dfrac{\sqrt{6} + \sqrt{2}}{4}.$$
- Tách $75^\circ = 45^\circ + 30^\circ$ (với $\tan 45^\circ = 1$, $\tan 30^\circ = \dfrac{1}{\sqrt{3}}$):
  $$\tan 75^\circ = \dfrac{\tan 45^\circ + \tan 30^\circ}{1 - \tan 45^\circ\tan 30^\circ} = \dfrac{1 + \dfrac{1}{\sqrt{3}}}{1 - \dfrac{1}{\sqrt{3}}} = \dfrac{\sqrt{3} + 1}{\sqrt{3} - 1} = \dfrac{(\sqrt{3} + 1)^2}{3 - 1} = 2 + \sqrt{3}.$$
</div>

<div class="textbook-example" markdown="1">
**Ví dụ 2 (Dùng công thức nhân đôi và hạ bậc).** Tính giá trị đúng của $\sin\dfrac{\pi}{8}$ và $\cos\dfrac{\pi}{8}$.

- Áp dụng công thức hạ bậc cho $a = \dfrac{\pi}{8}$ (để $2a = \dfrac{\pi}{4}$):
  $$\sin^2\dfrac{\pi}{8} = \dfrac{1 - \cos\dfrac{\pi}{4}}{2} = \dfrac{1 - \dfrac{\sqrt{2}}{2}}{2} = \dfrac{2 - \sqrt{2}}{4}.$$
- Vì $0 < \dfrac{\pi}{8} < \dfrac{\pi}{2}$ nên $\sin\dfrac{\pi}{8} > 0 \implies \sin\dfrac{\pi}{8} = \dfrac{\sqrt{2 - \sqrt{2}}}{2}$.
- Tương tự:
  $$\cos^2\dfrac{\pi}{8} = \dfrac{1 + \cos\dfrac{\pi}{4}}{2} = \dfrac{2 + \sqrt{2}}{4} \implies \cos\dfrac{\pi}{8} = \dfrac{\sqrt{2 + \sqrt{2}}}{2}.$$
</div>

<div class="textbook-example" markdown="1">
**Ví dụ 3 (Biến đổi tích thành tổng và tổng thành tích).** Tính giá trị biểu thức $B = \cos\dfrac{\pi}{12}\cos\dfrac{5\pi}{12}$.

- Áp dụng công thức tích thành tổng $\cos a\cos b = \dfrac{1}{2}\bigl[\cos(a - b) + \cos(a + b)\bigr]$:
  $$B = \dfrac{1}{2}\left[\cos\left(-\dfrac{4\pi}{12}\right) + \cos\dfrac{6\pi}{12}\right] = \dfrac{1}{2}\left(\cos\dfrac{\pi}{3} + \cos\dfrac{\pi}{2}\right) = \dfrac{1}{2}\left(\dfrac{1}{2} + 0\right) = \dfrac{1}{4}.$$
</div>

<div class="textbook-example" markdown="1">
**Ví dụ 4 (Biểu thức dạng $a\sin x + b\cos x$).** Rút gọn biểu thức $C = \sin x + \sqrt{3}\cos x$ về dạng $A\sin(x + \varphi)$.

- Đặt thừa số $\sqrt{1^2 + (\sqrt{3})^2} = 2$ ra ngoài:
  $$C = 2\left(\dfrac{1}{2}\sin x + \dfrac{\sqrt{3}}{2}\cos x\right) = 2\left(\sin x\cos\dfrac{\pi}{3} + \cos x\sin\dfrac{\pi}{3}\right) = 2\sin\left(x + \dfrac{\pi}{3}\right).$$
</div>

## Ứng dụng

Công thức lượng giác là công cụ không thể thiếu trong **kĩ thuật điện xoay chiều, xử lí tín hiệu và vật lí sóng**:

- **Tổng hợp hai dao động điều hòa cùng tần số:** Khi hai sóng âm thanh (hoặc hai dòng điện xoay chiều) có cùng tần số $\omega$ giao thoa với nhau, chẳng hạn $y_1 = A\sin(\omega t)$ và $y_2 = A\sin(\omega t + \varphi)$, ta dùng công thức **tổng thành tích**:
  $$y_1 + y_2 = A\bigl[\sin(\omega t) + \sin(\omega t + \varphi)\bigr] = 2A\cos\dfrac{\varphi}{2}\sin\left(\omega t + \dfrac{\varphi}{2}\right).$$
  Công thức này cho thấy ngay biên độ sóng tổng hợp là $2A\left\lvert \cos\dfrac{\varphi}{2} \right\rvert$: khi hai sóng cùng pha ($\varphi = 0$), biên độ tăng gấp đôi ($2A$); khi ngược pha ($\varphi = \pi$), chúng triệt tiêu nhau hoàn toàn ($0$) — đó chính là nguyên lí hoạt động của **tai nghe chống ồn chủ động (ANC)**!
- **Tính công suất điện tức thời:** Công thức hạ bậc $\sin^2(\omega t) = \dfrac{1 - \cos(2\omega t)}{2}$ giải thích vì sao công suất điện xoay chiều dao động với tần số gấp đôi ($2\omega$) và có giá trị trung bình bằng $\dfrac{1}{2}$ giá trị cực đại.

## Bài tập và mở rộng

### Bậc 1: Tính toán cơ bản

![Minh họa tách góc 15° = 45° - 30° và công thức hạ bậc]({{ site.baseurl }}/public/images/chapter43/ex_43_03_angle_diff.svg)

**Câu 1.** Tính giá trị đúng của $\sin 15^\circ$ và $\cos 75^\circ$.

<details markdown="1">
<summary>Đáp án</summary>

- $\sin 15^\circ = \sin(45^\circ - 30^\circ) = \sin 45^\circ\cos 30^\circ - \cos 45^\circ\sin 30^\circ = \dfrac{\sqrt{6} - \sqrt{2}}{4}$.
- $\cos 75^\circ = \sin 15^\circ = \dfrac{\sqrt{6} - \sqrt{2}}{4}$ (hai góc phụ nhau).

</details>

**Câu 2.** Cho $\cos 2a = \dfrac{1}{3}$. Tính giá trị của $\sin^2 a$ và $\cos^2 a$.

<details markdown="1">
<summary>Đáp án</summary>

Áp dụng công thức hạ bậc:
$$\sin^2 a = \dfrac{1 - \cos 2a}{2} = \dfrac{1 - 1/3}{2} = \dfrac{1}{3}; \qquad \cos^2 a = \dfrac{1 + \cos 2a}{2} = \dfrac{1 + 1/3}{2} = \dfrac{2}{3}.$$

</details>

### Bậc 2: Hiểu khái niệm

![Minh họa sơ đồ chọn công thức nhân đôi cos 2a]({{ site.baseurl }}/public/images/chapter43/ex_43_03_double_angle.svg)

**Câu 3.** Biết $\sin x + \cos x = \dfrac{1}{3}$. Không tính riêng $\sin x$ và $\cos x$, hãy tính $\sin 2x$.

<details markdown="1">
<summary>Đáp án</summary>

Bình phương hai vế: $(\sin x + \cos x)^2 = \dfrac{1}{9} \iff \sin^2 x + \cos^2 x + 2\sin x\cos x = \dfrac{1}{9} \iff 1 + \sin 2x = \dfrac{1}{9} \implies \sin 2x = -\dfrac{8}{9}$.

</details>

**Câu 4.** Nếu $\tan a = \dfrac{1}{2}$ và $\tan b = \dfrac{1}{3}$ (với $a, b \in \left(0; \dfrac{\pi}{2}\right)$), hãy tính $\tan(a + b)$ và suy ra số đo góc $a + b$.

<details markdown="1">
<summary>Đáp án</summary>

$$\tan(a + b) = \dfrac{\tan a + \tan b}{1 - \tan a\tan b} = \dfrac{\dfrac{1}{2} + \dfrac{1}{3}}{1 - \dfrac{1}{6}} = \dfrac{5/6}{5/6} = 1.$$
Vì $0 < a + b < \pi$ và $\tan(a + b) = 1$, nên $a + b = \dfrac{\pi}{4}$ (tức $45^\circ$).

</details>

### Bậc 3: Phân tích và Chứng minh

**Câu 5.** Chứng minh công thức nhân ba: $\sin 3a = 3\sin a - 4\sin^3 a$.

<details markdown="1">
<summary>Đáp án</summary>

Tách $3a = 2a + a$ rồi dùng công thức cộng và nhân đôi:
$$\begin{aligned}
\sin 3a &= \sin(2a + a) = \sin 2a\cos a + \cos 2a\sin a \\
&= (2\sin a\cos a)\cos a + (1 - 2\sin^2 a)\sin a \\
&= 2\sin a(1 - \sin^2 a) + \sin a - 2\sin^3 a \\
&= 3\sin a - 4\sin^3 a.
\end{aligned}$$

</details>

**Câu 6.** Rút gọn biểu thức: $M = \dfrac{\sin x + \sin 2x + \sin 3x}{\cos x + \cos 2x + \cos 3x}$ (giả sử mẫu thức khác $0$).

<details markdown="1">
<summary>Đáp án</summary>

Nhóm số hạng đầu và cuối ở cả tử và mẫu để áp dụng công thức tổng thành tích:
- Tử số: $(\sin 3x + \sin x) + \sin 2x = 2\sin 2x\cos x + \sin 2x = \sin 2x(2\cos x + 1)$.
- Mẫu số: $(\cos 3x + \cos x) + \cos 2x = 2\cos 2x\cos x + \cos 2x = \cos 2x(2\cos x + 1)$.
Rút gọn thừa số chung $(2\cos x + 1)$, ta được $M = \dfrac{\sin 2x}{\cos 2x} = \tan 2x$.

</details>

### Bậc 4: So sánh và Tư duy phản biện

**Câu 7.** Bạn Khoa muốn tính $\sin^2 x \cos^2 x$ theo $\cos 4x$ và viết: *"$\sin^2 x\cos^2 x = \dfrac{1}{4}\sin^2 2x = \dfrac{1}{4} \cdot \dfrac{1 + \cos 4x}{2} = \dfrac{1 + \cos 4x}{8}$."* Hãy kiểm tra từng bước biến đổi của bạn Khoa xem đúng hay sai.

<details markdown="1">
<summary>Đáp án</summary>

Bước đầu $\sin^2 x\cos^2 x = \dfrac{1}{4}(2\sin x\cos x)^2 = \dfrac{1}{4}\sin^2 2x$ là **đúng**.
Nhưng bước thứ hai áp dụng công thức hạ bậc **sai dấu**: $\sin^2 2x = \dfrac{1 - \cos 4x}{2}$, không phải $\dfrac{1 + \cos 4x}{2}$ (đó là công thức của $\cos^2 2x$).
Kết quả đúng phải là $\dfrac{1 - \cos 4x}{8}$.

</details>

**Câu 8.** Trong hai công thức $\cos 2a = 2\cos^2 a - 1$ và $\cos 2a = 1 - 2\sin^2 a$, tại sao khi rút gọn $\dfrac{1 + \cos 2a}{\sin 2a}$ ta nên chọn dạng $2\cos^2 a - 1$, còn khi rút gọn $\dfrac{1 - \cos 2a}{\sin 2a}$ lại nên chọn dạng $1 - 2\sin^2 a$?

<details markdown="1">
<summary>Đáp án</summary>

Mục tiêu là **triệt tiêu hằng số $1$** ở tử số để đưa về dạng tích đơn giản:
- Với $1 + \cos 2a$, thay $\cos 2a = 2\cos^2 a - 1$ sẽ triệt tiêu $1 - 1 = 0$, còn lại $2\cos^2 a$, chia cho $2\sin a\cos a$ ra ngay $\cot a$.
- Với $1 - \cos 2a$, thay $\cos 2a = 1 - 2\sin^2 a$ sẽ triệt tiêu $1 - 1 = 0$, còn lại $2\sin^2 a$, chia cho $2\sin a\cos a$ ra ngay $\tan a$.

</details>

### Bậc 5: Khám phá mở rộng

**Câu 9.** Trong hình học giải tích, một phép quay tâm $O$ góc $\varphi$ biến điểm $M(x; y)$ thành điểm $M'(x'; y')$. Hãy đặt $x = r\cos\alpha$, $y = r\sin\alpha$ rồi dùng **công thức cộng** cho $\cos(\alpha + \varphi)$ và $\sin(\alpha + \varphi)$ để tự tìm ra công thức tọa độ phép quay $(x'; y')$ theo $(x; y)$ và $\varphi$!

**Câu 10.** Hãy tính tổng $S = \cos\dfrac{\pi}{7} + \cos\dfrac{3\pi}{7} + \cos\dfrac{5\pi}{7}$ bằng cách nhân cả hai vế với $2\sin\dfrac{\pi}{7}$ rồi dùng công thức biến đổi tích thành tổng để tạo hiệu rút gọn liên tiếp (telescoping sum).

**Luyện tập thêm.**

**Bài tập 1 (Nhận biết).** Cho $\sin a = \dfrac{3}{5}$ và $\cos a = \dfrac{4}{5}$. Tính $\sin 2a$ và $\cos 2a$.

<details>
<summary>Đáp án</summary>

$\sin 2a = 2 \cdot \dfrac{3}{5} \cdot \dfrac{4}{5} = \dfrac{24}{25}$; $\;\cos 2a = \left(\dfrac{4}{5}\right)^2 - \left(\dfrac{3}{5}\right)^2 = \dfrac{7}{25}$.

</details>

**Bài tập 2 (Thông hiểu).** Rút gọn biểu thức: $A = \dfrac{\sin 3x + \sin x}{\cos 3x + \cos x}$.

<details>
<summary>Đáp án</summary>

Áp dụng công thức tổng thành tích:
$A = \dfrac{2\sin 2x\cos x}{2\cos 2x\cos x} = \tan 2x$ (với $\cos x \neq 0, \cos 2x \neq 0$).

</details>

**Bài tập 3 (Vận dụng).** Chứng minh $\sin^4 x + \cos^4 x = 1 - \dfrac{1}{2}\sin^2 2x$.

<details>
<summary>Đáp án</summary>

$\sin^4 x + \cos^4 x = (\sin^2 x + \cos^2 x)^2 - 2\sin^2 x\cos^2 x = 1 - \dfrac{1}{2}(2\sin x\cos x)^2 = 1 - \dfrac{1}{2}\sin^2 2x$.

</details>

## Tóm tắt

<div class="content-box summary-box textbook-block" markdown="1">
- Nhớ chắc **công thức cộng** $\to$ suy ra ngay **nhân đôi** (đặt $b = a$) và **hạ bậc** (rút $\cos^2 a, \sin^2 a$ từ $\cos 2a$).
- **Tích thành tổng** chuyển phép nhân $\sin, \cos$ thành tổng/hiệu; **tổng thành tích** gom tổng/hiệu về dạng tích để rút gọn phân thức hoặc giải phương trình.
</div>
