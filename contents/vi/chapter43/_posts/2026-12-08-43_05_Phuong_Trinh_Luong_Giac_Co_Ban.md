---
layout: post
title: "Phương trình lượng giác cơ bản"
chapter: '43'
order: 5
lang: vi
categories:
- chapter43
lesson_type: required
excerpt: "Công thức nghiệm của bốn phương trình lượng giác cơ bản sin x = m, cos x = m, tan x = m, cot x = m và cách chọn nghiệm trong khoảng."
---

Khác với phương trình bậc nhất hay bậc hai chỉ có $1$ hoặc $2$ nghiệm, một phương trình lượng giác như $\sin x = \dfrac{1}{2}$ có tới **vô số nghiệm** lặp đi lặp lại mỗi chu kì $2\pi$ — tương ứng với những thời điểm con lắc đi qua cùng một vị trí hoặc thủy triều đạt cùng một độ cao!

<div class="textbook-objectives" markdown="1">

**Mục tiêu học tập.** Sau bài học này, học sinh có thể:

- viết chính xác công thức nghiệm của $4$ **phương trình lượng giác cơ bản** ($\sin x = m$, $\cos x = m$, $\tan x = m$, $\cot x = m$);
- nhận biết nhanh các trường hợp đặc biệt ($m = 0, 1, -1$) và điều kiện có nghiệm ($\lvert m \rvert \le 1$);
- tìm nghiệm thuộc một khoảng hoặc đoạn cho trước (như $[0; 2\pi]$) và giải một số phương trình quy về dạng cơ bản.

</div>

## Bài toán mở đầu

Một cabin trên vòng đu quay khổng lồ quay đều sao cho độ cao $h$ (mét) của cabin so với mặt đất tại thời điểm $t$ (phút) được cho bởi $h(t) = 20\sin\left(\dfrac{\pi}{5}t - \dfrac{\pi}{2}\right) + 25$. Một hành khách muốn biết: trong vòng quay đầu tiên ($0 \le t \le 10$ phút), ở những thời điểm nào cabin đạt độ cao $35\text{ m}$? Đặt $h(t) = 35$, ta thu được phương trình $\sin\left(\dfrac{\pi}{5}t - \dfrac{\pi}{2}\right) = \dfrac{1}{2}$.

**Câu hỏi:** Tại sao phương trình $\sin x = m$ (với $\lvert m \rvert < 1$) lại có tới hai họ nghiệm khác nhau trong một vòng tròn, và làm thế nào để lọc ra đúng các nghiệm nằm trong khoảng thời gian cho trước?

## Trực giác và Khám phá

Để không bao giờ phải học vẹt công thức nghiệm, hãy nhìn ngay lên **đường tròn lượng giác** (hoặc đồ thị sóng):

- **Với $\sin x = m$ (cắt trục tung tại $y = m$):** Kẻ đường thẳng nằm ngang $y = m$.
  - Nếu $\lvert m \rvert > 1$, đường thẳng nằm ngoài đường tròn $\implies$ **vô nghiệm**.
  - Nếu $\lvert m \rvert < 1$, đường thẳng cắt đường tròn tại **hai điểm đối xứng nhau qua trục tung $Oy$**: một điểm ứng với góc $\alpha$, điểm còn lại ứng với góc bù $\pi - \alpha$. Sau mỗi vòng quay $+k2\pi$, điểm biểu diễn lại quay về đúng hai vị trí đó!
- **Với $\cos x = m$ (cắt trục hoành tại $x = m$):** Kẻ đường thẳng thẳng đứng $x = m$. Nếu $\lvert m \rvert < 1$, đường thẳng cắt đường tròn tại **hai điểm đối xứng nhau qua trục hoành $Ox$**: một điểm ứng với góc $\alpha$, điểm còn lại ứng với góc đối $-\alpha$, cùng cộng thêm $+k2\pi$.
- **Với $\tan x = m$ và $\cot x = m$:** Vì hàm $\tan$ và $\cot$ tuần hoàn với chu kì $\pi$, đường thẳng cắt đồ thị tại đúng **một điểm** trong mỗi chu kì $\pi$ (trên đường tròn lượng giác đó là hai điểm đối xứng nhau qua tâm $O$, cách nhau đúng nửa vòng $\pi$), nên chỉ có **một họ nghiệm** với đuôi $+k\pi$.

## Định nghĩa và Kết quả chính

<div class="textbook-theorem" markdown="1">
**Định lí 1 (Công thức nghiệm bốn phương trình lượng giác cơ bản, $k \in \mathbb{Z}$).**

1. **Phương trình $\sin x = m$:**
   - Nếu $\lvert m \rvert > 1$: phương trình **vô nghiệm**.
   - Nếu $\lvert m \rvert \le 1$: tồn tại góc $\alpha \in \left[-\dfrac{\pi}{2}; \dfrac{\pi}{2}\right]$ sao cho $\sin\alpha = m$. Khi đó:
     $$\sin x = \sin\alpha \iff \left[\begin{array}{l} x = \alpha + k2\pi \\ x = \pi - \alpha + k2\pi. \end{array}\right.$$
2. **Phương trình $\cos x = m$:**
   - Nếu $\lvert m \rvert > 1$: phương trình **vô nghiệm**.
   - Nếu $\lvert m \rvert \le 1$: tồn tại góc $\alpha \in [0; \pi]$ sao cho $\cos\alpha = m$. Khi đó:
     $$\cos x = \cos\alpha \iff \left[\begin{array}{l} x = \alpha + k2\pi \\ x = -\alpha + k2\pi. \end{array}\right.$$
3. **Phương trình $\tan x = m$:** Với mọi $m \in \mathbb{R}$, tồn tại $\alpha \in \left(-\dfrac{\pi}{2}; \dfrac{\pi}{2}\right)$ sao cho $\tan\alpha = m$:
   $$\tan x = \tan\alpha \iff x = \alpha + k\pi.$$
4. **Phương trình $\cot x = m$:** Với mọi $m \in \mathbb{R}$, tồn tại $\alpha \in (0; \pi)$ sao cho $\cot\alpha = m$:
   $$\cot x = \cot\alpha \iff x = \alpha + k\pi.$$
</div>

<div class="textbook-statement" markdown="1">
**Các trường hợp đặc biệt cần nhớ nhanh ($k \in \mathbb{Z}$).** Khi $m \in \{-1; 0; 1\}$, hai họ nghiệm của $\sin$ hoặc $\cos$ gộp lại thành một công thức rất gọn:

- $\sin x = 0 \iff x = k\pi$; $\qquad \sin x = 1 \iff x = \dfrac{\pi}{2} + k2\pi$; $\qquad \sin x = -1 \iff x = -\dfrac{\pi}{2} + k2\pi$.
- $\cos x = 0 \iff x = \dfrac{\pi}{2} + k\pi$; $\qquad \cos x = 1 \iff x = k2\pi$; $\qquad \cos x = -1 \iff x = \pi + k2\pi$.
</div>

<div class="content-box warning-box textbook-block" markdown="1">
**Lưu ý về lỗi sai thường gặp.**

- **Viết lẫn lộn độ và radian:** Nếu vế trái chứa radian (ví dụ $2x - \dfrac{\pi}{3}$), bắt buộc phải dùng radian ($\dfrac{\pi}{6} + k2\pi$); không viết $\dfrac{\pi}{6} + k360^\circ$ hoặc $30^\circ + k2\pi$.
- **Quên điều kiện $\lvert m \rvert \le 1$:** Khi gặp $\sin x = 2$ hoặc $\cos 3x = -\dfrac{5}{4}$, phải kết luận ngay **vô nghiệm**, không bấm máy tính $\arcsin$ hay $\arccos$.
- **Quên đối chiếu điều kiện xác định với phương trình chứa $\tan, \cot$ hoặc ẩn ở mẫu:** Sau khi giải ra họ nghiệm, luôn kiểm tra xem có giá trị nào làm mẫu thức bằng $0$ hay không.
</div>

## Ví dụ minh họa và Tính toán

<div class="textbook-example" markdown="1">
**Ví dụ 1 (Giải phương trình $\cos$ cơ bản).** Giải phương trình: $\cos\left(2x - \dfrac{\pi}{3}\right) = \dfrac{\sqrt{3}}{2}$.

Vì $\dfrac{\sqrt{3}}{2} = \cos\dfrac{\pi}{6}$, áp dụng công thức nghiệm của $\cos$:

$$\left[\begin{array}{l} 2x - \dfrac{\pi}{3} = \dfrac{\pi}{6} + k2\pi \\ 2x - \dfrac{\pi}{3} = -\dfrac{\pi}{6} + k2\pi \end{array}\right. \iff \left[\begin{array}{l} 2x = \dfrac{\pi}{2} + k2\pi \\ 2x = \dfrac{\pi}{6} + k2\pi \end{array}\right. \iff \left[\begin{array}{l} x = \dfrac{\pi}{4} + k\pi \\ x = \dfrac{\pi}{12} + k\pi \end{array}\right. \quad (k \in \mathbb{Z}).$$
</div>

<div class="textbook-example" markdown="1">
**Ví dụ 2 (Giải phương trình $\sin$ và $\cot$ với góc không đặc biệt).** Giải các phương trình sau:
a) $\sin 3x = \dfrac{1}{4}$; \qquad b) $\cot\left(x - \dfrac{\pi}{4}\right) = -1$.

- **Câu a:** Vì $\left\lvert \dfrac{1}{4} \right\rvert \le 1$, phương trình có nghiệm (dùng kí hiệu $\arcsin$):
  $$\left[\begin{array}{l} 3x = \arcsin\dfrac{1}{4} + k2\pi \\ 3x = \pi - \arcsin\dfrac{1}{4} + k2\pi \end{array}\right. \iff \left[\begin{array}{l} x = \dfrac{1}{3}\arcsin\dfrac{1}{4} + \dfrac{k2\pi}{3} \\ x = \dfrac{\pi}{3} - \dfrac{1}{3}\arcsin\dfrac{1}{4} + \dfrac{k2\pi}{3} \end{array}\right. \quad (k \in \mathbb{Z}).$$
- **Câu b:** Vì $-1 = \cot\left(-\dfrac{\pi}{4}\right)$ (hoặc $\cot\dfrac{3\pi}{4}$), ta có:
  $$x - \dfrac{\pi}{4} = -\dfrac{\pi}{4} + k\pi \iff x = k\pi \quad (k \in \mathbb{Z}).$$
</div>

<div class="textbook-example" markdown="1">
**Ví dụ 3 (Tìm nghiệm thuộc khoảng hoặc đoạn cho trước).** Tìm tất cả các nghiệm của phương trình $\sin\left(2x + \dfrac{\pi}{6}\right) = \dfrac{1}{2}$ thuộc đoạn $[0; \pi]$.

- Ta có $\dfrac{1}{2} = \sin\dfrac{\pi}{6}$, nên:
  $$\left[\begin{array}{l} 2x + \dfrac{\pi}{6} = \dfrac{\pi}{6} + k2\pi \\ 2x + \dfrac{\pi}{6} = \dfrac{5\pi}{6} + k2\pi \end{array}\right. \iff \left[\begin{array}{l} x = k\pi \\ x = \dfrac{\pi}{3} + k\pi \end{array}\right. \quad (k \in \mathbb{Z}).$$
- Lọc nghiệm thuộc đoạn $[0; \pi]$:
  - Với họ $x = k\pi$: $0 \le k\pi \le \pi \iff 0 \le k \le 1 \implies k \in \{0; 1\}$, được $x = 0$ và $x = \pi$.
  - Với họ $x = \dfrac{\pi}{3} + k\pi$: $0 \le \dfrac{\pi}{3} + k\pi \le \pi \iff -\dfrac{1}{3} \le k \le \dfrac{2}{3} \implies k = 0$, được $x = \dfrac{\pi}{3}$.
- Vậy phương trình có $3$ nghiệm thuộc $[0; \pi]$ là $x \in \left\{0; \dfrac{\pi}{3}; \pi\right\}$.
</div>

<div class="textbook-example" markdown="1">
**Ví dụ 4 (Đưa về phương trình cơ bản bằng biến đổi lượng giác).** Giải phương trình: $\cos 2x + 3\cos x + 2 = 0$.

- Áp dụng công thức nhân đôi $\cos 2x = 2\cos^2 x - 1$:
  $$(2\cos^2 x - 1) + 3\cos x + 2 = 0 \iff 2\cos^2 x + 3\cos x + 1 = 0.$$
- Đặt $t = \cos x$ ($-1 \le t \le 1$), phương trình thành $2t^2 + 3t + 1 = 0 \iff (t + 1)(2t + 1) = 0$:
  - $t = -1 \implies \cos x = -1 \iff x = \pi + k2\pi$.
  - $t = -\dfrac{1}{2} \implies \cos x = \cos\dfrac{2\pi}{3} \iff x = \pm\dfrac{2\pi}{3} + k2\pi$.
- Vậy phương trình có các nghiệm là $x = \pi + k2\pi$ và $x = \pm\dfrac{2\pi}{3} + k2\pi$ ($k \in \mathbb{Z}$).
</div>

## Ứng dụng

Quay lại **bài toán vòng đu quay** ở phần mở đầu: tìm thời điểm $t \in [0; 10]$ (phút) để cabin đạt độ cao $35\text{ m}$ với $h(t) = 20\sin\left(\dfrac{\pi}{5}t - \dfrac{\pi}{2}\right) + 25$:

- Giải phương trình $\sin\left(\dfrac{\pi}{5}t - \dfrac{\pi}{2}\right) = \dfrac{1}{2} = \sin\dfrac{\pi}{6}$:
  $$\left[\begin{array}{l} \dfrac{\pi}{5}t - \dfrac{\pi}{2} = \dfrac{\pi}{6} + k2\pi \\ \dfrac{\pi}{5}t - \dfrac{\pi}{2} = \dfrac{5\pi}{6} + k2\pi \end{array}\right. \iff \left[\begin{array}{l} \dfrac{\pi}{5}t = \dfrac{2\pi}{3} + k2\pi \\ \dfrac{\pi}{5}t = \dfrac{4\pi}{3} + k2\pi \end{array}\right. \iff \left[\begin{array}{l} t = \dfrac{10}{3} + 10k \\ t = \dfrac{20}{3} + 10k. \end{array}\right.$$
- Với $t \in [0; 10]$ (ứng với $k = 0$), ta được hai thời điểm: $t = \dfrac{10}{3} \approx 3{,}33$ phút ($3$ phút $20$ giây) khi cabin đang đi lên, và $t = \dfrac{20}{3} \approx 6{,}67$ phút ($6$ phút $40$ giây) khi cabin đang đi xuống!

## Bài tập và mở rộng

### Bậc 1: Tính toán cơ bản

![Minh họa nghiệm phương trình cos và sin trên đường tròn lượng giác]({{ site.baseurl }}/public/images/chapter43/ex_43_05_trig_eq_circle.svg)

**Câu 1.** Giải các phương trình lượng giác sau:
a) $\cos x = -\dfrac{\sqrt{2}}{2}$; \qquad b) $\sin\left(x - \dfrac{\pi}{4}\right) = \dfrac{\sqrt{3}}{2}$.

<details markdown="1">
<summary>Đáp án</summary>

a) $\cos x = \cos\dfrac{3\pi}{4} \iff x = \pm\dfrac{3\pi}{4} + k2\pi$ ($k \in \mathbb{Z}$).

b) $\sin\left(x - \dfrac{\pi}{4}\right) = \sin\dfrac{\pi}{3} \iff \left[\begin{array}{l} x - \dfrac{\pi}{4} = \dfrac{\pi}{3} + k2\pi \\ x - \dfrac{\pi}{4} = \dfrac{2\pi}{3} + k2\pi \end{array}\right. \iff \left[\begin{array}{l} x = \dfrac{7\pi}{12} + k2\pi \\ x = \dfrac{11\pi}{12} + k2\pi \end{array}\right.$ ($k \in \mathbb{Z}$).

</details>

**Câu 2.** Giải phương trình: $\sqrt{3}\cot 2x - 1 = 0$.

<details markdown="1">
<summary>Đáp án</summary>

$$\cot 2x = \dfrac{1}{\sqrt{3}} = \cot\dfrac{\pi}{3} \iff 2x = \dfrac{\pi}{3} + k\pi \iff x = \dfrac{\pi}{6} + \dfrac{k\pi}{2} \quad (k \in \mathbb{Z}).$$

</details>

### Bậc 2: Hiểu khái niệm

![Minh họa 4 điểm biểu diễn nghiệm x = π/6 + kπ/2 trên đường tròn]({{ site.baseurl }}/public/images/chapter43/ex_43_05_cot_period.svg)

**Câu 3.** Trong các phương trình sau, phương trình nào **vô nghiệm**? Giải thích nhanh không cần giải chi tiết:
a) $\sin 5x = \dfrac{\pi}{3}$; \qquad b) $\tan 2x = 100$; \qquad c) $\cos x + \sin x = 2$.

<details markdown="1">
<summary>Đáp án</summary>

- a) **Vô nghiệm**, vì $\dfrac{\pi}{3} \approx 1{,}047 > 1$.
- b) **Có nghiệm**, vì tập giá trị của hàm $\tan$ là toàn bộ $\mathbb{R}$ (mọi $m \in \mathbb{R}$ đều có nghiệm).
- c) **Vô nghiệm**, vì $\cos x + \sin x = \sqrt{2}\sin\left(x + \dfrac{\pi}{4}\right) \le \sqrt{2} < 2$.

</details>

**Câu 4.** Phương trình $\sin 3x = \sin x$ có thể viết nghiệm thành hai họ gì? Có thể rút gọn chúng thành một công thức đơn giản hơn không?

<details markdown="1">
<summary>Đáp án</summary>

$$\sin 3x = \sin x \iff \left[\begin{array}{l} 3x = x + k2\pi \\ 3x = \pi - x + k2\pi \end{array}\right. \iff \left[\begin{array}{l} 2x = k2\pi \\ 4x = \pi + k2\pi \end{array}\right. \iff \left[\begin{array}{l} x = k\pi \\ x = \dfrac{\pi}{4} + \dfrac{k\pi}{2} \end{array}\right. \quad (k \in \mathbb{Z}).$$
*(Hai họ này biểu diễn $6$ điểm khác nhau trên đường tròn lượng giác nên giữ nguyên cả hai họ.)*

</details>

### Bậc 3: Phân tích và Chứng minh

**Câu 5.** Giải phương trình $\dfrac{\sin 2x}{\cos x - 1} = 0$.

<details markdown="1">
<summary>Đáp án</summary>

- Điều kiện xác định: $\cos x \neq 1 \iff x \neq k2\pi$ ($k \in \mathbb{Z}$).
- Phương trình tương đương với $\sin 2x = 0 \iff 2x = m\pi \iff x = \dfrac{m\pi}{2}$ ($m \in \mathbb{Z}$).
- Trên đường tròn lượng giác, $x = \dfrac{m\pi}{2}$ gồm $4$ điểm: $0$, $\dfrac{\pi}{2}$, $\pi$, $-\dfrac{\pi}{2}$. Đối chiếu điều kiện $x \neq k2\pi$, ta **loại** điểm $0$ (tức loại $m$ chẵn dạng $4n$, còn lại $x = \dfrac{\pi}{2} + l\pi$ và $x = \pi + l2\pi$).

</details>

**Câu 6.** Tính tổng tất cả các nghiệm của phương trình $\cos 2x = \dfrac{1}{2}$ thuộc đoạn $[0; 2\pi]$.

<details markdown="1">
<summary>Đáp án</summary>

$\cos 2x = \cos\dfrac{\pi}{3} \iff x = \pm\dfrac{\pi}{6} + k\pi$ ($k \in \mathbb{Z}$).
Trong đoạn $[0; 2\pi]$:
- Họ $x = \dfrac{\pi}{6} + k\pi$ cho $x = \dfrac{\pi}{6}$ ($k = 0$) và $x = \dfrac{7\pi}{6}$ ($k = 1$).
- Họ $x = -\dfrac{\pi}{6} + k\pi$ cho $x = \dfrac{5\pi}{6}$ ($k = 1$) và $x = \dfrac{11\pi}{6}$ ($k = 2$).
Tổng các nghiệm là $\dfrac{\pi + 5\pi + 7\pi + 11\pi}{6} = \dfrac{24\pi}{6} = 4\pi$.

</details>

### Bậc 4: So sánh và Tư duy phản biện

**Câu 7.** Bạn Dũng giải phương trình $\sin x = \dfrac{1}{2}$ bằng cách viết nghiệm dưới dạng độ: *"$\sin x = \sin 30^\circ \iff x = 30^\circ + k2\pi$ hoặc $x = 150^\circ + k2\pi$."* Lỗi sai nghiêm trọng trong cách viết của bạn Dũng là gì?

<details markdown="1">
<summary>Đáp án</summary>

Bạn Dũng đã **trộn lẫn đơn vị độ ($30^\circ$) và đơn vị radian ($k2\pi$)** trong cùng một công thức! Nếu tính $k = 1$, $30^\circ + 2\pi$ là vô nghĩa vì không thể cộng trực tiếp độ với số thực radian. Phải sửa thành $x = 30^\circ + k360^\circ$ (theo độ) hoặc $x = \dfrac{\pi}{6} + k2\pi$ (theo radian).

</details>

**Câu 8.** Khi giải phương trình $\cos^2 x = \dfrac{1}{2}$, có hai bạn làm theo hai cách khác nhau:
- Bạn A khai căn: $\cos x = \pm\dfrac{\sqrt{2}}{2}$, thu được $4$ họ nghiệm $\pm\dfrac{\pi}{4} + k2\pi$ và $\pm\dfrac{3\pi}{4} + k2\pi$.
- Bạn B dùng công thức hạ bậc: $\dfrac{1 + \cos 2x}{2} = \dfrac{1}{2} \iff \cos 2x = 0 \iff x = \dfrac{\pi}{4} + \dfrac{k\pi}{2}$.
Hai tập nghiệm của bạn A và bạn B có trùng nhau không? Cách nào gọn hơn?

<details markdown="1">
<summary>Đáp án</summary>

Hai tập nghiệm **hoàn toàn trùng nhau** (cùng biểu diễn $4$ điểm chính giữa của $4$ cung phần tư trên đường tròn lượng giác). Tuy nhiên, cách dùng công thức hạ bậc của **bạn B** gọn hơn rất nhiều vì gộp được cả $4$ điểm vào **một họ nghiệm duy nhất** $x = \dfrac{\pi}{4} + \dfrac{k\pi}{2}$.

</details>

### Bậc 5: Khám phá mở rộng

**Câu 9.** Giải phương trình bậc nhất đối với $\sin x$ và $\cos x$: $\sqrt{3}\sin x + \cos x = \sqrt{2}$ bằng cách chia hai vế cho $\sqrt{(\sqrt{3})^2 + 1^2} = 2$ rồi đưa về phương trình $\sin$ cơ bản!

**Câu 10.** Hãy tìm cách biểu diễn tất cả các nghiệm của phương trình $\sin x = \sin\alpha$ chỉ bằng **một công thức duy nhất** dùng $(-1)^k$: $x = (-1)^k\alpha + k\pi$ ($k \in \mathbb{Z}$). Hãy kiểm tra với $k$ chẵn ($k = 2m$) và $k$ lẻ ($k = 2m + 1$) xem công thức gộp này có khớp hoàn toàn với hai họ nghiệm chuẩn hay không!

**Luyện tập thêm.**

**Bài tập 1 (Nhận biết).** Giải phương trình: $\sin x = \dfrac{\sqrt{2}}{2}$.

<details>
<summary>Đáp án</summary>

$\sin x = \sin\dfrac{\pi}{4} \iff x = \dfrac{\pi}{4} + k2\pi$ hoặc $x = \dfrac{3\pi}{4} + k2\pi$ ($k \in \mathbb{Z}$).

</details>

**Bài tập 2 (Thông hiểu).** Giải phương trình: $\tan\left(x + \dfrac{\pi}{6}\right) = \sqrt{3}$.

<details>
<summary>Đáp án</summary>

$\tan\left(x + \dfrac{\pi}{6}\right) = \tan\dfrac{\pi}{3} \iff x + \dfrac{\pi}{6} = \dfrac{\pi}{3} + k\pi \iff x = \dfrac{\pi}{6} + k\pi$ ($k \in \mathbb{Z}$).

</details>

**Bài tập 3 (Vận dụng).** Tìm tất cả các nghiệm của phương trình $\cos 2x = 0$ thuộc khoảng $(0; \pi)$.

<details>
<summary>Đáp án</summary>

$\cos 2x = 0 \iff 2x = \dfrac{\pi}{2} + k\pi \iff x = \dfrac{\pi}{4} + k\dfrac{\pi}{2}$ ($k \in \mathbb{Z}$).
Thử các giá trị $k$ để $0 < x < \pi$:
- $k = 0 \implies x = \dfrac{\pi}{4}$ (nhận);
- $k = 1 \implies x = \dfrac{3\pi}{4}$ (nhận).
Vậy có $2$ nghiệm là $\dfrac{\pi}{4}$ và $\dfrac{3\pi}{4}$.

</details>

## Tóm tắt

<div class="content-box summary-box textbook-block" markdown="1">
- $\sin$ và $\cos$ có $2$ họ nghiệm với đuôi **$+ k2\pi$** (trừ các giá trị đặc biệt $0, \pm 1$), điều kiện có nghiệm $\lvert m \rvert \le 1$.
- $\tan$ và $\cot$ chỉ có $1$ họ nghiệm với đuôi **$+ k\pi$**, có nghiệm với mọi $m \in \mathbb{R}$.
- Không được viết lẫn lộn độ ($^\circ$) và radian ($\pi$) trong cùng một công thức nghiệm!
</div>
