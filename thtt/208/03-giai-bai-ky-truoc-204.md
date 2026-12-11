---
layout: thtt_article
title: "Giải bài kì trước (Các bài của số 204: T1/204 – T10/204 và L1/204 – L2/204)"
slug: "03-giai-bai-ky-truoc-204"
section: "Giải bài kì trước"
author: "Nhiều tác giả"
issue: 208
month: "10"
year: 1994
magazine_pages: "5–10"
pages: "5–10"
lang: vi
permalink: /thtt/208/03-giai-bai-ky-truoc-204/
---

<figure class="thtt-fig">
  <img src="{{ '/public/thtt/208/photos/giai-bai-ky-truoc.webp' | relative_url }}" alt="Mục Giải bài kì trước — THTT Số 208">
</figure>

### Bài T1/204

**Đề bài:** Chứng minh rằng tồn tại các số nguyên dương $x, y, z, t$ thỏa mãn đẳng thức:

$$19x^2 + 5y^9 + 1890z^{1945} = t^{1993}.$$

*(Lưu ý: ở đề in gốc chữ $z^{1945}$ bị sắp nhầm thành $x^{1945}$.)*

**Lời giải:** Ta chứng minh tồn tại vô hạn bộ số nguyên dương $(x, y, z, t)$ thỏa mãn đẳng thức. Đặt $a = 2 \cdot 9 \cdot 1945 = 35010$, ta có $a \equiv 1129 \pmod{1993}$. Vì $1993$ là số nguyên tố nên tồn tại vô hạn số nguyên dương $n$ sao cho $an + 1$ chia hết cho $1993$.

Chú ý rằng $19 + 5 + 1890 = 1914$. Do đó nếu đặt:

$$x = 1914^{\frac{an}{2}}, \quad y = 1914^{\frac{an}{9}}, \quad z = 1914^{\frac{an}{1945}}, \quad t = 1914^{\frac{an + 1}{1993}},$$

thì $x, y, z, t$ đều là số nguyên dương và:

$$19x^2 + 5y^9 + 1890z^{1945} = (19 + 5 + 1890) \cdot 1914^{an} = 1914^{an + 1} = t^{1993}.$$

*Nhận xét (Tố Nguyên):* Nhiều bạn đọc từ các trường THCS/PTTH ở Hà Nội, Hà Tây, Hải Hưng, Nghệ An và Hà Tĩnh đã gửi lời giải tốt.

---

### Bài T2/204

**Đề bài:** Giải hệ phương trình:

$$x^4 - 2y = y^4 - 2z = z^4 - 2x = -\frac{1}{2}.$$

**Lời giải:** Ta có $2y = x^4 + \dfrac{1}{2} > 0 \implies y > 0$. Tương tự $x > 0$ và $z > 0$.

Nếu $x > y$ thì từ phương trình $z^4 - 2x = x^4 - 2y$ suy ra $z^4 - x^4 = 2(x - y) > 0 \implies z > x$ (vì $x, z > 0$). Lập luận tương tự từ $z > x$ suy ra $y > z$, dẫn tới $y > z > x > y$, mâu thuẫn. Vậy $x \le y$ $(1)$. Giả sử $y > x$ cũng dẫn tới mâu thuẫn, nên $y \le x$ $(2)$. Từ $(1)$ và $(2)$ suy ra $x = y$, và tương tự $x = y = z$.

Hệ trở thành phương trình một ẩn:

$$x^4 - 2x + \frac{1}{2} = 0 \iff (x^4 + 2x^2 + 1) - 2\left(x^2 + x + \frac{1}{4}\right) = 0$$

$$\iff (x^2 + 1)^2 - 2\left(x + \frac{1}{2}\right)^2 = 0 \iff \left(x^2 + 1 - \sqrt{2}\,x - \frac{\sqrt{2}}{2}\right)\left(x^2 + 1 + \sqrt{2}\,x + \frac{\sqrt{2}}{2}\right) = 0.$$

Nhân tử thứ hai vô nghiệm (vì $\Delta = 2 - 4\left(1 + \frac{\sqrt{2}}{2}\right) < 0$), còn nhân tử thứ nhất cho hai nghiệm dương:

$$x_{1,2} = y_{1,2} = z_{1,2} = \frac{\sqrt{2}}{2}\left(1 \pm \sqrt{\sqrt{2} - 1}\right).$$

*Nhận xét (Đặng Viễn):* Có $51$ bài giải gửi về, trong đó chỉ $2$ bài sai; nhiều lời giải tốt đến từ Hà Nội, Hà Bắc, Hà Tây, Minh Hải và Quảng Ngãi.

---

### Bài T3/204

**Đề bài:** Cho hình vuông $ABCD$. Trên cạnh $BC$ và $CD$ lấy hai điểm tương ứng $M$ và $N$ sao cho $\widehat{MAN} = 45^\circ$. Đường chéo $BD$ cắt $AM$ và $AN$ lần lượt tại $I$ và $K$. Chứng minh $S_{\triangle CIK} = S_{MNIK}$.

<figure class="thtt-fig">
  <img src="{{ '/public/thtt/208/figures/fig-06-t3-204.svg' | relative_url }}" alt="Hình minh họa Bài T3/204 — Hình vuông ABCD với góc MAN bằng 45 độ">
  <figcaption>Hình minh họa Bài T3/204</figcaption>
</figure>

**Lời giải:** Vì $C$ đối xứng với $A$ qua $BD$ nên $S_{\triangle CIK} = S_{\triangle AIK}$. Do đó điều phải chứng minh tương đương với:

$$S_{\triangle AIK} = S_{MNIK} \iff S_{\triangle AIK} = \frac{1}{2} S_{\triangle AMN}.$$

Vì $\widehat{IAN} = \widehat{IDN} = 45^\circ$ nên tứ giác $IADN$ nội tiếp, suy ra $AI \perp IN$. Tương tự $AK \perp KM$, nên tứ giác $MIKN$ nội tiếp.

Từ đó $\widehat{AIK} = \widehat{ANM}$ và $\widehat{AKI} = \widehat{AMN}$, suy ra $\triangle AKI \sim \triangle AMN$. Trong các tam giác vuông $\triangle AKM$ và $\triangle AIN$ có góc nhọn bằng $45^\circ$, ta rút ra:

$$\frac{AK}{AM} = \frac{AI}{AN} = \cos 45^\circ = \frac{1}{\sqrt{2}}.$$

Vậy:

$$\frac{S_{\triangle AIK}}{S_{\triangle AMN}} = \frac{AK \cdot AI}{AM \cdot AN} = \frac{1}{2} \implies S_{\triangle AIK} = S_{MNIK} = S_{\triangle CIK}.$$

*Nhận xét (Vũ Kim Thủy):* Nhiều bạn THCS trên cả nước (Hà Nội, Hà Tây, Nam Hà, Nghệ An, Quảng Trị, Thừa Thiên – Huế, Bình Định, Ninh Thuận, TP. Hồ Chí Minh, Vĩnh Long) đã có lời giải đúng và ngắn gọn.

---

### Bài T4/204

**Đề bài:** Cho số thực $a$. Xét dãy số $\{x_n\}$ xác định bởi $x_0 = a$, $x_{n+1} = \left|x_n - 2^{-n}\right|$ với mọi $n = 0, 1, 2, \dots$. Chứng minh rằng dãy $\{x_n\}$ có giới hạn hữu hạn khi $n \to +\infty$ và hãy tìm giới hạn ấy.

**Lời giải** *(theo Lê Anh Vũ, 10CT Quốc học Huế)*:

- **Trường hợp $a < 0$ hoặc $a > 2$:** Bằng quy nạp theo $n$, dễ chứng minh $x_n > 2^{-n+1}$ với mọi $n \in \mathbb{N}^*$. Suy ra $x_{n+1} = x_n - 2^{-n}$ với mọi $n \in \mathbb{N}^*$, nên với mọi $n \ge 2$:

$$x_n = x_1 - \sum_{k=1}^{n-1} 2^{-n+k} = x_1 - \left(1 - 2^{-n+1}\right) = |a - 1| - 1 + 2^{-n+1}.$$

Vì $\lim_{n\to\infty} 2^{-n+1} = 0$, ta suy ra $\lim_{n\to\infty} x_n = |a - 1| - 1$.

- **Trường hợp $0 \le a \le 2$:** Bằng quy nạp theo $n$, chứng minh được $0 \le x_n \le 2^{-n+1}$ với mọi $n \in \mathbb{N}^*$. Theo nguyên lí kẹp, vì $\lim_{n\to\infty} 2^{-n+1} = 0$ nên $\lim_{n\to\infty} x_n = 0$.

Tóm lại:

$$\lim_{n\to\infty} x_n = \begin{cases} |a - 1| - 1 & \text{nếu } a < 0 \text{ hoặc } a > 2, \\ 0 & \text{nếu } 0 \le a \le 2, \end{cases}$$

hay viết gọn là $\displaystyle\lim_{n\to\infty} x_n = \frac{1}{2}\big(|a| + |a - 2|\big) - 1$.

*Nhận xét (Nguyễn Khắc Minh):* Tỉ lệ bài giải sai là $\frac{6}{27}$, chủ yếu do vận dụng chưa chính xác định lí kẹp về giới hạn dãy số. Nhiều lời giải xuất sắc đến từ Biên Hòa, Huế, Thanh Hóa, Ninh Bình, Hà Nội, Hải Hưng và Hải Phòng.

---

### Bài T5/204

**Đề bài:** Cho $x_1, x_2, \dots, x_n \ge 0$ ($n \ge 2$, $n \in \mathbb{N}$) thỏa mãn $x_1 + x_2 + \dots + x_n = 1$. Đặt:

$$Q_n = x_1 x_2 \dots x_{n-1} + x_2 x_3 \dots x_n + \dots + x_1 x_2 \dots x_{n-2} x_n.$$

Chứng minh rằng $Q_n \le \dfrac{1}{n^{n-2}}$. Dấu bằng xảy ra khi nào?

**Lời giải — Cách 1** *(theo Nguyễn Thị Hải Yến, 10CT Quốc học Huế)*:

Ta chứng minh bài toán tổng quát hơn: với $x_1, \dots, x_n \ge 0$ ($n \ge 2$), đặt $S_n = x_1 + \dots + x_n$, thì:

$$Q_n \le \frac{S_n^{n-1}}{n^{n-2}},$$

dấu bằng xảy ra khi $n = 2$ hoặc $x_1 = x_2 = \dots = x_n$.

- Với $n = 2$: hiển nhiên $Q_2 = S_2 = \dfrac{S_2^1}{2^0}$.
- Với $n = 3$: $Q_3 = x_2 x_3 + x_1 x_3 + x_1 x_2 \le \dfrac{(x_1 + x_2 + x_3)^2}{3} = \dfrac{S_3^2}{3^1}$, dấu bằng khi $x_1 = x_2 = x_3$.
- Giả sử bất đẳng thức đúng với $n = k \ge 3$. Xét $k + 1$ số không âm $x_1, \dots, x_{k+1}$, không mất tổng quát giả sử $x_{k+1} = \min\{x_1, \dots, x_{k+1}\}$. Khi đó $0 \le x_{k+1} \le \dfrac{S_{k+1}}{k + 1}$ và:

$$Q_{k+1} = x_1 x_2 \dots x_k + x_{k+1}\left(x_2 x_3 \dots x_k + \dots + x_1 x_2 \dots x_{k-1}\right)$$

$$\le \left(\frac{S_{k+1} - x_{k+1}}{k}\right)^k + x_{k+1} \cdot \frac{(S_{k+1} - x_{k+1})^{k-1}}{k^{k-2}} = \frac{(S_{k+1} - x_{k+1})^{k-1}\big[S_{k+1} + (k^2 - 1)x_{k+1}\big]}{k^k}.$$

Xét hàm $f(x) = (S_{k+1} - x)^{k-1}\big[S_{k+1} + (k^2 - 1)x\big]$ trên $\left[0, \dfrac{S_{k+1}}{k + 1}\right]$. Ta có:

$$f'(x) = (k - 1)k(S_{k+1} - x)^{k-2}\big[S_{k+1} - (k + 1)x\big] \ge 0,$$

nên $f(x)$ đồng biến trên đoạn này. Suy ra:

$$Q_{k+1} \le \frac{f(x_{k+1})}{k^k} \le \frac{f\!\left(\frac{S_{k+1}}{k + 1}\right)}{k^k} = \frac{S_{k+1}^k}{(k + 1)^{k-1}}.$$

Dấu bằng xảy ra $\iff x_1 = \dots = x_k$ và $x_{k+1} = \dfrac{S_{k+1}}{k + 1} \iff x_1 = x_2 = \dots = x_{k+1}$. Theo nguyên lí quy nạp, với $S_n = 1$ ta có điều phải chứng minh.

**Cách 2** *(theo Võ Hoàng Trung, THPT chuyên Trà Vinh)*:

Với $n = 2$ hiển nhiên $Q_2 = 1 = \dfrac{1}{2^0}$. Với $n \ge 3$, xét đa thức:

$$P(x) = (x - x_1)(x - x_2)\dots(x - x_n) = x^n - x^{n-1} + \dots + (-1)^{n-1} Q_n x + (-1)^n x_1 \dots x_n.$$

Vì $P(x)$ có $n$ nghiệm thực không âm $x_1, \dots, x_n$, theo định lí Rolle đạo hàm $P'(x) = n x^{n-1} - (n - 1)x^{n-2} + \dots + (-1)^{n-1} Q_n$ có $n - 1$ nghiệm thực không âm $x_1^*, \dots, x_{n-1}^*$ thỏa mãn:

$$x_1^* + \dots + x_{n-1}^* = \frac{n - 1}{n}, \qquad x_1^* x_2^* \dots x_{n-1}^* = \frac{Q_n}{n}.$$

Áp dụng bất đẳng thức Côsi cho $n - 1$ số không âm $x_1^*, \dots, x_{n-1}^*$:

$$\frac{Q_n}{n} \le \left(\frac{1}{n}\right)^{n-1} \iff Q_n \le \frac{1}{n^{n-2}}.$$

Dấu bằng xảy ra $\iff n = 2$ hoặc $x_1 = x_2 = \dots = x_n = \dfrac{1}{n}$.

*Nhận xét (Nguyễn Khắc Minh):* Trong $38$ bài gửi về có $16$ bài sai do hiểu nhầm bất đẳng thức cơ bản và $36$ bạn quên trường hợp dấu bằng $n = 2$.

---

### Bài T6/204

**Đề bài:** Tìm tất cả các số nguyên dương $n$ để phương trình $x^n + (x + 2)^n + (2 - x)^n = 0$ có nghiệm hữu tỉ.

**Lời giải** *(của Nguyễn Trọng Nghĩa, Việt Trì, Vĩnh Phú và Nguyễn Tuấn Hải, Mari Quyri, Hà Nội)*:

Dễ thấy $x = 0$ không phải là nghiệm. Chia hai vế cho $x^n$ và đặt $t = \dfrac{2}{x}$, bài toán quy về tìm nghiệm hữu tỉ của phương trình:

$$1 + (t + 1)^n + (t - 1)^n = 0 \qquad (2).$$

Với $n$ chẵn, vế trái dương nên phương trình vô nghiệm. Với $n$ lẻ, khai triển $(2)$ được:

$$2t^n + 2 C_n^2 t^{n-2} + \dots + 2 C_n^{n-1} t + 1 = 0 \qquad (3).$$

Nếu $t_0 = \dfrac{p}{q}$ tối giản là nghiệm hữu tỉ của $(3)$ thì $q \mid 2$ và $p \mid 1$, suy ra $t_0 \in \left\{\pm 1, \pm \dfrac{1}{2}\right\}$.

- Thử trực tiếp thấy $1$ và $\dfrac{1}{2}$ không là nghiệm; $t_0 = -1$ thỏa mãn khi $n = 1$ (ứng với $x = -2$).
- Với $t_0 = -\dfrac{1}{2}$ thay vào $(2)$ được $1 - \left(\dfrac{3}{2}\right)^n + \left(\dfrac{1}{2}\right)^n = 0 \iff 3^n = 2^n + 1 \iff 1 = \left(\dfrac{2}{3}\right)^n + \left(\dfrac{1}{3}\right)^n$. Khi $n = 1$ thỏa mãn $(2)$ cho $t_0 = -\frac{1}{2}$? Chú ý với $n = 1$, phương trình $(2)$ là $1 + (t + 1) + (t - 1) = 2t + 1 = 0$ có nghiệm duy nhất $t_0 = -\dfrac{1}{2}$ (ứng với $x = -4$); còn với $n > 1$ thì $\left(\dfrac{2}{3}\right)^n + \left(\dfrac{1}{3}\right)^n < \dfrac{2}{3} + \dfrac{1}{3} = 1$, vô nghiệm.

Vậy phương trình có nghiệm hữu tỉ khi và chỉ khi $n = 1$.

*Nhận xét (Đặng Hùng Thắng):* Bài toán nhận được nhiều cách giải đa dạng; bạn Nguyễn Tuấn Hải còn nhận xét kết luận vẫn đúng khi thay số $2$ bằng một số hữu tỉ khác $0$ bất kì.

---

### Bài T7/204

**Đề bài:** Chứng minh rằng phương trình $x^5 + x + 1 = 0$ có nghiệm số thực duy nhất là:

$$x_0 = \frac{1}{3}\left(1 - \sqrt[3]{\frac{25 + \sqrt{621}}{2}} - \sqrt[3]{\frac{25 - \sqrt{621}}{2}}\right).$$

**Lời giải** *(của Nguyễn Thị Hải Yến, 10CT Quốc học Huế và Vũ Thu Hương, 9CT Hải Hưng)*:

Phân tích đa thức thành nhân tử:

$$x^5 + x + 1 = 0 \iff (x^3 - x^2 + 1)(x^2 + x + 1) = 0.$$

Vì $x^2 + x + 1 > 0$ với mọi $x \in \mathbb{R}$, phương trình tương đương với $x^3 - x^2 + 1 = 0$.

Đặt $m = \sqrt[3]{\dfrac{25 + \sqrt{621}}{2}}$ và $n = \sqrt[3]{\dfrac{25 - \sqrt{621}}{2}}$. Khi đó $m^3 + n^3 = 25$ và $mn = \sqrt[3]{\dfrac{625 - 621}{4}} = 1$. Ta cần kiểm tra $x_0 = \dfrac{1 - m - n}{3}$ là nghiệm của $x^3 - x^2 + 1 = 0$:

$$\frac{1}{27}(1 - m - n)^3 - \frac{1}{9}(1 - m - n)^2 + 1 = 0 \iff 25 - (m^3 + n^3) - 3mn(m + n) + 3(m + n) = 0.$$

Vì $m^3 + n^3 = 25$ và $mn = 1$ nên đẳng thức trên đúng. Mặt khác, hàm số $f(x) = x^5 + x + 1$ đồng biến trên $\mathbb{R}$ nên nghiệm thực $x_0$ là duy nhất.

*Nhận xét (Đặng Hùng Thắng):* Nhiều bạn giải tốt bài này; lưu ý rằng bài toán sẽ khó hơn hẳn nếu yêu cầu *"Giải phương trình $x^5 + x + 1 = 0$"*.

---

### Bài T8/204

**Đề bài:** Chứng minh đẳng thức:

$$\frac{1}{\sin^2 \dfrac{2\pi}{7}} + \frac{1}{\sin^2 \dfrac{3\pi}{7}} + \frac{1}{\sin^2 \dfrac{6\pi}{7}} = 8 \qquad (1).$$

**Lời giải — Cách 1 (Phương pháp trực tiếp):**

Sử dụng các công thức $\dfrac{1}{\sin^2 \alpha} = 1 + \cot^2 \alpha$, $\cot^2 \alpha - 1 = 2\cot 2\alpha \cot \alpha$, và $\cot x \cot y + \cot y \cot z + \cot z \cot x = 1$ khi $x + y + z = \pi$:

$$(1) \iff \left(\cot^2 \frac{2\pi}{7} - 1\right) + \left(\cot^2 \frac{3\pi}{7} - 1\right) + \left(\cot^2 \frac{6\pi}{7} - 1\right) = 2$$

$$\iff 2\cot\frac{4\pi}{7}\cot\frac{2\pi}{7} + 2\cot\frac{6\pi}{7}\cot\frac{3\pi}{7} + 2\cot\frac{12\pi}{7}\cot\frac{6\pi}{7} = 2$$

$$\iff \cot\frac{4\pi}{7}\cot\frac{2\pi}{7} + \cot\frac{\pi}{7}\cot\frac{4\pi}{7} + \cot\frac{2\pi}{7}\cot\frac{\pi}{7} = 1 \quad \text{(đúng vì }\frac{4\pi}{7} + \frac{2\pi}{7} + \frac{\pi}{7} = \pi\text{)}.$$

**Cách 2 (Phương pháp gián tiếp):**

Nhận thấy $t \in \left\{\dfrac{2\pi}{7}, \dfrac{3\pi}{7}, \dfrac{6\pi}{7}\right\}$ đều thỏa mãn phương trình $\sin^2 4t = \sin^2 3t$. Đặt $x = \sin^2 t$, ta có:

$$16x(1 - x)(1 - 2x)^2 = x(3 - 4x)^2 \iff 64x^3 - 112x^2 + 56x - 7 = 0 \quad (x \ne 0).$$

Ba nghiệm phân biệt của phương trình bậc ba này là $x_1 = \sin^2 \dfrac{2\pi}{7}$, $x_2 = \sin^2 \dfrac{3\pi}{7}$, $x_3 = \sin^2 \dfrac{6\pi}{7}$. Theo định lí Viét:

$$x_1 x_2 + x_2 x_3 + x_3 x_1 = \frac{56}{64}, \qquad x_1 x_2 x_3 = \frac{7}{64}.$$

Do đó:

$$\frac{1}{x_1} + \frac{1}{x_2} + \frac{1}{x_3} = \frac{x_1 x_2 + x_2 x_3 + x_3 x_1}{x_1 x_2 x_3} = \frac{56}{7} = 8.$$

*Nhận xét (Nguyễn Văn Mậu):* Tòa soạn nhận được trên $100$ bài giải với nhiều biến thể độc đáo và mở rộng thú vị.

---

### Bài T9/204

**Đề bài:** Cho tam giác $ABC$. Dựng ra phía ngoài tam giác đó ba tam giác cân $AC_1B$, $BA_1C$, $CB_1A$ có các cạnh đáy $AB, BC, CA$ và góc ở đáy là $\alpha$. Chứng minh rằng ba đường thẳng $AA_1, BB_1, CC_1$ đồng quy.

**Lời giải:** Không mất tính tổng quát, giả sử $\hat{A} \ge \hat{B} \ge \hat{C}$. Xảy ra ba trường hợp:

**1) $\hat{A} + \alpha < 180^\circ$ (Hình 1):** Hạ $BH_1 \perp AA_1$, $CH_2 \perp AA_1$. Gọi $M, N, P$ lần lượt là giao điểm của $AA_1, BB_1, CC_1$ với $BC, CA, AB$.

<figure class="thtt-fig">
  <img src="{{ '/public/thtt/208/figures/fig-07-t9-204-h1.svg' | relative_url }}" alt="Hình 1 Bài T9/204 — Trường hợp góc A + alpha < 180 độ">
  <figcaption>Hình 1 — Trường hợp $\hat{A} + \alpha < 180^\circ$</figcaption>
</figure>

Ta có:

$$\frac{\overline{MB}}{\overline{MC}} = -\frac{MB}{MC} = -\frac{BH_1}{CH_2} = -\frac{S_{\triangle ABA_1}}{S_{\triangle ACA_1}} = -\frac{c \cdot BA_1 \cdot \sin(B + \alpha)}{b \cdot CA_1 \cdot \sin(C + \alpha)} = \frac{-c\sin(B + \alpha)}{b\sin(C + \alpha)}.$$

Tương tự:

$$\frac{\overline{NC}}{\overline{NA}} = \frac{-a\sin(C + \alpha)}{c\sin(A + \alpha)}, \qquad \frac{\overline{PA}}{\overline{PB}} = \frac{-b\sin(A + \alpha)}{a\sin(B + \alpha)}.$$

Nhân ba tỉ số trên theo từng vế được $\dfrac{\overline{PA}}{\overline{PB}} \cdot \dfrac{\overline{MB}}{\overline{MC}} \cdot \dfrac{\overline{NC}}{\overline{NA}} = -1$. Theo định lí Sêva, $AA_1, BB_1, CC_1$ đồng quy.

**2) $\hat{A} + \alpha = 180^\circ$:** Khi đó $A, C, B_1$ và $A, B, C_1$ thẳng hàng, nên $AA_1, BB_1, CC_1$ đồng quy tại $A$.

**3) $\hat{A} + \alpha > 180^\circ$ (Hình 2):**

<figure class="thtt-fig">
  <img src="{{ '/public/thtt/208/figures/fig-08-t9-204-h2.svg' | relative_url }}" alt="Hình 2 Bài T9/204 — Trường hợp góc A + alpha > 180 độ">
  <figcaption>Hình 2 — Trường hợp $\hat{A} + \alpha > 180^\circ$</figcaption>
</figure>

Lập luận tương tự về dấu các tỉ số đoạn thẳng có hướng, ta vẫn thu được $\dfrac{\overline{PA}}{\overline{PB}} \cdot \dfrac{\overline{MB}}{\overline{MC}} \cdot \dfrac{\overline{NC}}{\overline{NA}} = -1$, suy ra $AA_1, BB_1, CC_1$ đồng quy.

*Nhận xét (Đặng Viễn):* Có $48$ bài giải gửi về, trong đó chỉ $1$ bài sai do xét riêng trường hợp $\alpha = 60^\circ$.

---

### Bài T10/204

**Đề bài:** Cho hình tứ diện $ABCD$. Tìm tập hợp (quỹ tích) những điểm $M$ nằm trong tứ diện mà tổng các khoảng cách từ $M$ đến ba mặt bất kì của tứ diện đã cho lớn hơn khoảng cách từ đó đến mặt còn lại.

**Lời giải:** Gọi $x, y, z, t$ lần lượt là khoảng cách từ điểm $M$ trong tứ diện đến các mặt $(BCD), (CDA), (DAB), (ABC)$.

**Bước 1:** Tìm quỹ tích các điểm $M$ trong tứ diện thỏa mãn $x + y + z = t$ (Bài T10/181).

Với ba điểm không thẳng hàng $M_1, M_2, M_3$ và mặt phẳng $\pi$ không cắt các cạnh của $\triangle M_1 M_2 M_3$, mọi điểm $M \in (M_1 M_2 M_3)$ đều biểu diễn được dưới dạng:

$$\overrightarrow{OM} = \alpha \overrightarrow{OM_1} + \beta \overrightarrow{OM_2} + \gamma \overrightarrow{OM_3} \qquad (\alpha + \beta + \gamma = 1).$$

Chiếu vuông góc lên $\pi$ (với hình chiếu $M', M_i'$), chọn $O \equiv O'$ suy ra $\overrightarrow{MM'} = \alpha \overrightarrow{M_1 M_1'} + \beta \overrightarrow{M_2 M_2'} + \gamma \overrightarrow{M_3 M_3'}$. Vì các điểm nằm cùng một phía của $\pi$ nên các khoảng cách $d = d(M, \pi)$ và $d_i = d(M_i, \pi)$ thỏa mãn:

$$d = \alpha d_1 + \beta d_2 + \gamma d_3 \qquad (5).$$

Gọi $I$ là tâm mặt cầu nội tiếp tứ diện $ABCD$ (tại $I$ có $x = y = z = t$). Sáu mặt phẳng phân giác của sáu nhị diện $(IDA), (IDB), (IDC), (IBC), (ICA), (IAB)$ cắt các cạnh đối diện $BC, CA, AB, DA, DB, DC$ lần lượt tại $P, Q, R, P', Q', R'$. Tại $P'$ có $x = t, y = z = 0$; tại $Q'$ có $y = t, z = x = 0$; tại $R'$ có $z = t, x = y = 0$.

Áp dụng $(5)$ cho bộ ba điểm $P', Q', R'$, suy ra tại mọi điểm thuộc miền tam giác $P'Q'R'$ (kể cả biên) đều có $x + y + z = t$.

<figure class="thtt-fig">
  <img src="{{ '/public/thtt/208/figures/fig-09-t10-204.svg' | relative_url }}" alt="Hình minh họa Bài T10/204 — Khối bát diện PQRP'Q'R' trong tứ diện ABCD">
  <figcaption>Hình minh họa Bài T10/204 — Khối bát diện $K(P, Q, R, Q', R', P')$ nội tiếp tứ diện $ABCD$</figcaption>
</figure>

**Bước 2 & Bước 3:** Xét điểm $U$ nằm trong tứ diện nhỏ $DP'Q'R'$ cho $x + y + z < t$; còn điểm $V$ nằm trong khối chóp cụt $ABCP'Q'R'$ cho $x + y + z > t$.

**Bước 4 (Kết luận):** Quỹ tích cần tìm là **khối bát diện** $K(P, Q, R, Q', R', P')$ bỏ đi $4$ miền tam giác $P'Q'R', P'QR, Q'RP$ và $R'PQ$ (tức là tập hợp các điểm thỏa mãn đồng thời $x < y + z + t$, $y < z + t + x$, $z < t + x + y$ và $t < x + y + z$).

*Nhận xét (Nguyễn Đăng Phát):* Nhiều bạn đã biết đưa về Bài T10/181, nhưng chưa nhận ra hình dạng quỹ tích là một khối bát diện $6$ đỉnh với ba đường chéo $PP', QQ', RR'$ đồng quy tại tâm $I$ mặt cầu nội tiếp.

---

### Bài L1/204

**Đề bài:** Một thanh $AB$ đồng chất, tiết diện đều, đầu $A$ được dựng trên mặt phẳng nằm ngang, đầu $B$ được giữ bằng một lực hợp với phương thẳng đứng một góc $\beta$. Ở vị trí cân bằng, thanh $AB$ hợp với phương thẳng đứng một góc $\alpha$. Hệ số ma sát nhỏ nhất giữa thanh $AB$ và mặt phẳng ngang để nó có thể nằm cân bằng với mọi $30^\circ \le \alpha \le 45^\circ$ là $k_m = \dfrac{1}{3}$. Hãy xác định góc $\beta$.

<figure class="thtt-fig">
  <img src="{{ '/public/thtt/208/figures/fig-10-l1-204.svg' | relative_url }}" alt="Hình minh họa Bài L1/204 — Thanh AB cân bằng dưới tác dụng của các lực N, Fms, P, F">
  <figcaption>Sơ đồ phân tích lực tác dụng lên thanh $AB$ (Bài L1/204)</figcaption>
</figure>

**Lời giải:** Gọi phản lực pháp tuyến của sàn là $N$, lực ma sát là $F_{\text{ms}}$, chiều dài thanh là $2l$, trọng lực $\vec{P}$ đặt tại trung điểm $C$ của $AB$, lực giữ đầu $B$ là $\vec{F}$. Xét trục quay qua $O$ (giao điểm của giá các lực $\vec{P}$ và $\vec{F}$), điều kiện cân bằng mômen cho:

$$N \cdot l\sin\alpha = F_{\text{ms}}\,(l\cos\alpha + OC) \qquad (1).$$

Trong tam giác $OBC$, theo định lí sin:

$$\frac{l}{\sin\beta} = \frac{OC}{\sin(\alpha + \beta)} \implies OC = \frac{l(\sin\alpha\cos\beta + \cos\alpha\sin\beta)}{\sin\beta} \qquad (2).$$

Thay $(2)$ vào $(1)$ và sử dụng $F_{\text{ms}} \le k N$:

$$F_{\text{ms}} = \frac{N}{2\cot\alpha + \cot\beta} \le k N \implies k \ge \frac{1}{2\cot\alpha + \cot\beta} \qquad (3).$$

Để $(3)$ đúng với mọi $30^\circ \le \alpha \le 45^\circ$ thì:

$$k \ge \frac{1}{2\cot 45^\circ + \cot\beta} = \frac{1}{2 + \cot\beta} \implies k_m = \frac{1}{2 + \cot\beta}.$$

Theo đề bài $k_m = \dfrac{1}{3}$, suy ra $\cot\beta = 1$, hay $\beta = 45^\circ$.

*Nhận xét (MT):* Có $3$ bạn đọc ở Thái Bình, Huế và Nam Định có lời giải tốt và đúng.

---

### Bài L2/204

**Đề bài:** Cho mạch điện như hình vẽ, với $E = 220\text{ V}$, $r = 10{,}1\ \Omega$, $R = 8\ \Omega$, $R_{A_1} = R_{A_2} = R_{A_3} = 10\ \Omega$, $R_{V_1} = R_{V_2}$. Bỏ qua điện trở của khóa $K$ và dây nối. Khi $K$ mở, vôn kế $V_1$ chỉ giá trị gấp $100$ lần vôn kế $V_2$. Hãy tính số chỉ của các vôn kế và ampe kế lúc $K$ mở và lúc $K$ đóng.

<figure class="thtt-fig">
  <img src="{{ '/public/thtt/208/figures/fig-11-l2-204.svg' | relative_url }}" alt="Sơ đồ mạch điện Bài L2/204">
  <figcaption>Sơ đồ mạch điện Bài L2/204</figcaption>
</figure>

**Hướng dẫn giải:** Trong mỗi trường hợp, vẽ lại mạch tương đương, tính điện trở mạch ngoài rồi áp dụng định luật Ôm cho toàn mạch. Số chỉ ampe kế là cường độ dòng điện qua nó, số chỉ vôn kế là $U_V = I_V R_V$.

- **Khi $K$ mở:** Từ điều kiện $U_{V_1} = 100 U_{V_2}$ rút ra $R_{V_1} = R_{V_2} = 99 R_A = 990\ \Omega$; điện trở toàn mạch $R_{\text{tm}} = R_{\text{ngoài}} + r = 1100\ \Omega$, suy ra dòng chính $I_c = 0{,}2\text{ A} = I_{A_1}$. Các số chỉ còn lại:

$$U_{V_1} = 198\text{ V}, \quad U_{V_2} = 1{,}98\text{ V}, \quad I_{A_3} = 0{,}198\text{ A}, \quad I_{A_2} = 0.$$

- **Khi $K$ đóng:** Điện trở toàn mạch $R_{\text{ngoài}} + r = 1096{,}8\ \Omega$, suy ra $I_c \approx 0{,}2\text{ A}$. Các số chỉ:

$$U_{V_1} = 198\text{ V}, \quad I_{A_2} = 0{,}134\text{ A}, \quad I_{A_1} = I_c - I_{A_2} = 0{,}066\text{ A}, \quad U_{V_2} = 0{,}6534\text{ V}, \quad I_{A_3} = 0{,}06534\text{ A}.$$

*Nhận xét (OK):* Có $25$ bạn giải đúng, trong đó $6$ lời giải nổi bật từ Hải Phòng, Thái Bình, Huế và Hà Nội.
