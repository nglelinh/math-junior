---
layout: thtt_article
title: "Giải bài kì trước (Bài T1/198 – Bài T10/198 và L1/198 – L2/198)"
slug: "03-giai-bai-ky-truoc-198"
section: "Giải bài kì trước"
author: "Ban biên tập"
issue: 202
month: "4"
year: 1994
magazine_pages: "4–9"
pages: "4–9"
lang: vi
permalink: /thtt/202/03-giai-bai-ky-truoc-198/
---

<figure class="thtt-fig">
  <img src="{{ '/public/thtt/202/photos/giai-bai-ky-truoc.webp' | relative_url }}" alt="Giải bài kì trước — Toán học và Tuổi trẻ Số 202">
</figure>

## Bài T1/198

**Đề bài:** Chứng minh rằng có vô số số chia hết cho $19^{5^{1993}}$ mà trong biểu diễn thập phân của các số đó không có các chữ số $0, 1, 2, 3$.

**Lời giải** *(theo bài giải của Vũ Tất Thắng, Hà Nội và Lê Vũ Long, Thanh Hóa)*:

Gọi $a \in \mathbb{N}$ là một chữ số sao cho trong biểu diễn thập phân của nó không có các chữ số $0, 1, 2, 3$ (chẳng hạn $a \in \{4, 5, 6, 7, 8, 9\}$, hoặc tổng quát chọn bất kỳ số tự nhiên $a$ không chứa $0,1,2,3$). Xét dãy gồm $19^{5^{1993}} + 1$ số:
$$a,\; \overline{aa},\; \dots,\; \underbrace{\overline{a\ldots a}}_{19^{5^{1993}} + 1 \text{ chữ số } a}.$$

Đem chia $19^{5^{1993}} + 1$ số khác nhau này cho $19^{5^{1993}}$. Theo nguyên tắc Đirichlê sẽ có ít nhất $2$ số khi chia cho $19^{5^{1993}}$ cho cùng số dư. Giả sử đó là $\underbrace{\overline{a\ldots a}}_{m}$ và $\underbrace{\overline{a\ldots a}}_{n}$ ($m > n$). Như vậy:
$$\underbrace{\overline{a\ldots a}}_{m} - \underbrace{\overline{a\ldots a}}_{n} \;\vdots\; 19^{5^{1993}}$$
hay
$$\underbrace{\overline{a\ldots a}}_{m-n}\underbrace{0\ldots 0}_{n} \;\vdots\; 19^{5^{1993}}, \quad \text{tức là} \quad \underbrace{\overline{a\ldots a}}_{m-n} \times 10^n \;\vdots\; 19^{5^{1993}}.$$

Nhưng $(10, 19) = 1$ suy ra $\left(10^n,\, 19^{5^{1993}}\right) = 1$, do đó:
$$\underbrace{\overline{a\ldots a}}_{m-n} \;\vdots\; 19^{5^{1993}}.$$

Vì ta có thể chọn vô số cách ghép (hoặc lặp lại khối $m-n$ chữ số $a$ tuỳ ý, cũng như chọn chữ số $a \in \{4,5,6,7,8,9\}$), tồn tại vô số số chia hết cho $19^{5^{1993}}$ mà trong biểu diễn thập phân không có các chữ số $0, 1, 2, 3$ (đpcm).

*Nhận xét (Tố Nguyên):* Một số bạn đã mở rộng bài toán thay $19^{5^{1993}}$ bằng số tự nhiên $M$ bất kì thỏa mãn $(M, 10) = 1$.

---

## Bài T2/198

**Đề bài:** Đặt $h_n = 1 + \dfrac{1}{3} + \dfrac{1}{5} + \dots + \dfrac{1}{2n - 1}$. Chứng minh rằng với mọi $n \in \mathbb{Z}^+$ ta có:
$$\frac{1}{h_1^2} + \frac{1}{3h_2^2} + \frac{1}{5h_3^2} + \dots + \frac{1}{(2n - 1)h_n^2} < 2.$$

**Lời giải** *(theo bài giải của Nguyễn Anh Tú, Hà Nội)*:

Với $k \in \mathbb{Z}^+$ và $k \ge 2$ ta có:
$$\frac{1}{(2k - 1)h_k^2} = \frac{1}{(2k - 1)\left(h_{k-1} + \dfrac{1}{2k - 1}\right)h_k} < \frac{1}{(2k - 1)h_{k-1}h_k} = \frac{h_k - h_{k-1}}{h_{k-1}h_k} = \frac{1}{h_{k-1}} - \frac{1}{h_k}.$$

Suy ra:
$$\frac{1}{h_1^2} + \frac{1}{3h_2^2} + \frac{1}{5h_3^2} + \dots + \frac{1}{(2n - 1)h_n^2} < 1 + \left(\frac{1}{h_1} - \frac{1}{h_2}\right) + \left(\frac{1}{h_2} - \frac{1}{h_3}\right) + \dots + \left(\frac{1}{h_{n-1}} - \frac{1}{h_n}\right) = 1 + \frac{1}{h_1} - \frac{1}{h_n} < 1 + \frac{1}{h_1} = 2 \quad \text{(đpcm)}.$$

*Nhận xét (Lê Thống Nhất):* Chỉ có 2 bạn giải sai đáng tiếc; nhiều học sinh THCS ở Hà Nội, Hải Hưng, Vĩnh Phú, Vĩnh Long, Hà Tây gửi lời giải đúng và gọn gàng.

---

## Bài T3/198

**Đề bài:** Cho $\triangle ABC$ có $\widehat{A} = 50^\circ$, $\widehat{B} = 70^\circ$, $\widehat{C} = 60^\circ$ nội tiếp trong đường tròn tâm $O$ bán kính $R$. Các tia $BO, CO$ cắt $AC$ và $AB$ lần lượt tại $D$ và $E$. Gọi $H$ là trực tâm $\triangle ABC$. Chứng minh $\triangle DEH$ là tam giác đều.

**Lời giải:**

<figure class="thtt-fig">
  <img src="{{ '/public/thtt/202/figures/fig-07-t3-198.svg' | relative_url }}" alt="Hình vẽ giải Bài T3/198 — Chứng minh tam giác DEH đều">
  <figcaption>Hình vẽ giải Bài T3/198</figcaption>
</figure>

Dễ dàng chứng minh được các tam giác $ODC$ và $EBC$ cân tại $C$ (vì $\widehat{CDO} = \widehat{COD} = 80^\circ$, $\widehat{CEB} = \widehat{CBE} = 70^\circ$). Vẽ đường cao $CF$. Suy ra $\widehat{C_1} = \widehat{C_2} = \widehat{C_3} = 20^\circ$. Trên $CF$ lấy điểm $H$ và trên $CB$ lấy điểm $K$ thỏa mãn:
$$CK = CH = CO = CD = R.$$

Ta có $\triangle CDK$ đều nên $DK = R \;(1)$. Do $CF$ là trục đối xứng của $EB$ và $OK$ nên $\triangle BEO = \triangle EBK$ (c.g.c). Suy ra:
$$EK = BO = R \;(2) \quad \text{và} \quad \widehat{EKB} = \widehat{EOB} = 80^\circ.$$

Từ $(1)$ và $(2)$ suy ra $\triangle EKD$ cân tại $K$ và có $\widehat{EKD} = 180^\circ - 80^\circ - 60^\circ = 40^\circ$. Suy ra $\widehat{KED} = 70^\circ$. Mà $\widehat{KEC} = \widehat{KCE} = 40^\circ$, suy ra $\widehat{DEC} = 30^\circ$.

Mặt khác do $H$ và $D$ đối xứng nhau qua $CO$ nên $ED = EH$ và $\widehat{HEC} = \widehat{DEC} = 30^\circ$. Suy ra $\triangle EDH$ đều $(3)$.

Ta lại có $\widehat{HBC} = \widehat{HEC}$ (đối xứng), suy ra $\widehat{HBC} = 30^\circ$. Mà $\widehat{C} = 60^\circ$ nên $BH \perp AC$. Vậy $H$ chính là trực tâm của $\triangle ABC \;(4)$.

Từ $(3)$ và $(4)$ suy ra đpcm.

*Nhận xét (Vũ Kim Thủy):* Nhiều bạn học sinh THCS và PTTH trên cả nước (Vĩnh Phú, Nam Hà, Hải Hưng, Hà Nội, Thanh Hóa, Hà Tĩnh, Huế, Quy Nhơn, Đồng Nai) đã gửi lời giải tốt cho bài toán này.

---

## Bài T4/198

**Đề bài:** Cho $p$ là một số nguyên tố lẻ. Chứng minh rằng tổng các lũy thừa bậc $p$ của $p$ số nguyên liên tiếp chia hết cho $p^2$.

**Lời giải:**

Ta chỉ cần giả thiết $p$ là số tự nhiên lẻ. Xét $p$ số nguyên liên tiếp $m, m+1, \dots, m+p-1$; khi chia cho $p$ được $p$ số dư khác nhau nên tập các số dư là $X = \{0; 1; 2; \dots; p - 1\}$.

Giả sử $m + i$ chia cho $p$ dư $j$ với $i, j \in X$ thì $m + i = pk + j$ với $k \in \mathbb{Z}$. Do đó:
$$(m + i)^p - j^p = (pk + j)^p - j^p = \sum_{t=0}^{p-2} C_p^t (pk)^{p-t} j^t + p\cdot(pk)\cdot j^{p-1} + j^p - j^p$$
$$= p^2 \sum_{t=0}^{p-2} C_p^t p^{p-(t+2)} k^{p-t} j^t + p^2 k j^{p-1} \equiv 0 \pmod{p^2}.$$

Suy ra:
$$A = m^p + (m+1)^p + \dots + (m+p-1)^p \equiv B = 1^p + 2^p + \dots + (p-1)^p \pmod{p^2}.$$

Vì $p$ tự nhiên lẻ nên:
$$B = \left[1^p + (p-1)^p\right] + \left[2^p + (p-2)^p\right] + \dots + \left[\left(\frac{p-1}{2}\right)^p + \left(\frac{p+1}{2}\right)^p\right].$$

Nhưng với $j \in \left\{1; 2; \dots; \dfrac{p-1}{2}\right\}$ thì:
$$j^p + (p - j)^p = p^2 \sum_{t=0}^{p-2} C_p^t p^{p-(t+2)} j^t (-1)^t + p^2 j^{p-1} \equiv 0 \pmod{p^2}.$$

Do đó $B \equiv 0 \pmod{p^2} \Rightarrow A \equiv 0 \pmod{p^2}$.

*Nhận xét (Lê Thống Nhất):* Có 118 bạn gửi lời giải về và đều giải đúng. Nhiều bạn đề nghị đổi chữ "tố" ở đề ra thành chữ "dương" (chỉ cần $p$ tự nhiên lẻ là đủ).

---

## Bài T5/198

**Đề bài:** Cho $13$ số thực $a_1, \dots, a_{13}$ khác nhau đôi một. Chứng minh rằng tồn tại $a_j$ và $a_k$, $1 \le j, k \le 13$ sao cho:
$$0 < \frac{a_j - a_k}{1 + a_j a_k} < \sqrt{\frac{2 - \sqrt{3}}{2 + \sqrt{3}}}.$$

**Lời giải** *(của đa số các bạn)*:

Đặt $a_i = \tan x_i$, với $x_i \in \left(-\dfrac{\pi}{2}, \dfrac{\pi}{2}\right)$, $i = 1, \dots, 13$.

Không mất tổng quát, giả sử $a_1 < a_2 < \dots < a_{13}$. Khi đó:
$$-\frac{\pi}{2} < x_1 < x_2 < \dots < x_{13} < \frac{\pi}{2} < x_1 + \pi.$$

Đoạn $[x_1,\, x_1 + \pi]$ có độ dài $\pi$ được chia thành $13$ đoạn bởi các điểm $x_2, x_3, \dots, x_{13}$. Vậy tồn tại ít nhất một đoạn có độ dài $\le \dfrac{\pi}{13}$.

- Nếu $0 < x_i - x_{i-1} \le \dfrac{\pi}{13} < \dfrac{\pi}{12}$ ($i \in \{2, \dots, 13\}$) thì:
  $$0 < \tan(x_i - x_{i-1}) < \tan\frac{\pi}{12} \Leftrightarrow 0 < \frac{\tan x_i - \tan x_{i-1}}{1 + \tan x_i \tan x_{i-1}} < \tan\frac{\pi}{12} \Leftrightarrow 0 < \frac{a_i - a_{i-1}}{1 + a_i a_{i-1}} < \tan\frac{\pi}{12}. \tag{1}$$
- Nếu $0 < (x_1 + \pi) - x_{13} \le \dfrac{\pi}{13} < \dfrac{\pi}{12}$ thì:
  $$0 < \tan(x_1 + \pi - x_{13}) < \tan\frac{\pi}{12} \Leftrightarrow 0 < \tan(x_1 - x_{13}) < \tan\frac{\pi}{12} \Leftrightarrow 0 < \frac{a_1 - a_{13}}{1 + a_1 a_{13}} < \tan\frac{\pi}{12}. \tag{2}$$

Mặt khác:
$$\tan\frac{\pi}{12} = \tan\left(\frac{\pi}{3} - \frac{\pi}{4}\right) = 2 - \sqrt{3} = \sqrt{\frac{2 - \sqrt{3}}{2 + \sqrt{3}}}. \tag{3}$$

Từ $(1), (2)$ và $(3)$ suy ra đpcm.

*Nhận xét (Nguyễn Văn Mậu):*
1) Kết luận mạnh hơn của bài toán theo cách chứng minh trên là $0 < \dfrac{a_j - a_k}{1 + a_j a_k} \le \tan\dfrac{\pi}{13}$.
2) Một số bạn ở chuyên toán Trần Phú (Hải Phòng) cho cách giải khác bằng cách chia đường tròn đơn vị thành 13 cặp (26 góc) rồi áp dụng nguyên lí Đirichlê.

---

## Bài T6/198

**Đề bài:** Giải phương trình:
$$12\left(\sqrt{(x + 1)^2 + 1} + \sqrt{x^2 + \left(\frac{31}{12}\right)^2}\right) = \sqrt{1993}.$$

**Lời giải:**

Trên mặt phẳng với hệ tọa độ Đề-các vuông góc lấy các điểm $A(-1, -1)$; $B\!\left(0, \dfrac{31}{12}\right)$ và xét điểm $X(x, 0)$ nằm trên trục hoành. Hiển nhiên có:
$$XA + XB \ge AB \quad \forall X \in \text{trục hoành}. \tag{1}$$

Vì tung độ của $A, B$ trái dấu nên $A, B$ nằm khác phía đối với trục hoành; do đó đoạn thẳng $AB$ cắt trục hoành tại điểm $C$. Từ đó suy ra dấu "$=$" ở $(1)$ xảy ra $\Leftrightarrow X \equiv C \;(2)$.

Dễ thấy đường thẳng $AB$ có phương trình $43x - 12y + 31 = 0$, suy ra điểm $C$ có tọa độ $\left(-\dfrac{31}{43}, 0\right)$ và do vậy $X \equiv C \Leftrightarrow x = -\dfrac{31}{43} \;(3)$.

Viết lại $(1)$ dưới dạng:
$$\sqrt{(x + 1)^2 + 1} + \sqrt{x^2 + \left(\frac{31}{12}\right)^2} \ge \frac{\sqrt{1993}}{12} \quad \forall x \in \mathbb{R}. \tag{4}$$

Khi đó, theo $(2)$ và $(3)$, dấu "$=$" ở $(4)$ xảy ra $\Leftrightarrow x = -\dfrac{31}{43}$. Điều này chứng tỏ phương trình đã cho có duy nhất nghiệm $x = -\dfrac{31}{43}$.

*Nhận xét (Nguyễn Khắc Minh):* Tòa soạn nhận được 163 lời giải trên cả nước, chủ yếu theo ba hướng: bình phương đưa về phương trình bậc hai, dùng phương pháp hình học, hoặc dùng bất đẳng thức Mincôpxki $\sqrt{a^2+b^2} + \sqrt{c^2+d^2} \ge \sqrt{(a+c)^2+(b+d)^2}$. Cần lưu ý tránh các sai sót phổ biến: quên điều kiện khi bình phương hai vế, hay ghi điều kiện dấu bằng của Mincôpxki/vectơ mà thiếu điều kiện cùng hướng ($ac + bd \ge 0$).

---

## Bài T7/198

**Đề bài:** Hỏi có tồn tại hay không một hàm số liên tục $f: \mathbb{R} \to \mathbb{R}$ sao cho:
$$4f(x)f\!\left(x + \frac{\pi}{3}\right)f\!\left(x + \frac{2\pi}{3}\right) - [f(x)]^3 - \left[f\!\left(x + \frac{\pi}{3}\right)\right]^3 - \left[f\!\left(x + \frac{2\pi}{3}\right)\right]^3 = \cos^2 x + \cos^2\!\left(x + \frac{\pi}{3}\right) + \cos^2\!\left(x + \frac{2\pi}{3}\right) \quad \forall x \in \mathbb{R}.$$

**Lời giải** *(tất cả các bạn)*:

Xét $g(x) = \cos^2 x + \cos^2\!\left(x + \dfrac{\pi}{3}\right) + \cos^2\!\left(x + \dfrac{2\pi}{3}\right)$. Ta có:
$$g(x) = \cos^2 x + \left(\frac{1}{2}\cos x - \frac{\sqrt{3}}{2}\sin x\right)^2 + \left(-\frac{1}{2}\cos x - \frac{\sqrt{3}}{2}\sin x\right)^2 = \cos^2 x + \frac{1}{2}\cos^2 x + \frac{3}{2}\sin^2 x = \frac{3}{2} \quad \forall x.$$

Nếu $f(x)$ là hàm tuần hoàn chu kì $\dfrac{\pi}{3}$ thì vế trái bằng $[f(x)]^3$. Vậy nếu chọn hàm hằng:
$$f(x) = \sqrt[3]{\frac{3}{2}}$$
thì $f(x)$ là hàm liên tục và thỏa mãn điều kiện đặt ra.

*Nhận xét (Nguyễn Văn Mậu):* Các bạn gửi lời giải đến đều cho lời giải đúng. Nếu hạn chế trong lớp hàm tuần hoàn chu kì $\pi$ thì có thể dựng được lớp tất cả các hàm thỏa mãn phương trình; còn nếu hạn chế trong lớp hàm tuần hoàn chu kì $\dfrac{\pi}{3}$ thì nghiệm trên là duy nhất.

---

## Bài T8/198

**Đề bài:** Cho số nguyên dương $n > 1$. Giả sử có $n$ số nguyên $x_1, x_2, \dots, x_n$. Thay tất cả các số này tương ứng bởi các số
$$\frac{x_1 + x_2}{2},\; \frac{x_2 + x_3}{2},\; \dots,\; \frac{x_{n-1} + x_n}{2},\; \frac{x_n + x_1}{2}.$$
Với các số mới nhận được lại làm như thế, v.v... Hãy tìm điều kiện cần và đủ đối với $x_1, x_2, \dots, x_n$ để trong toàn bộ quá trình thực hiện việc thay số trên ta luôn chỉ nhận được các số nguyên.

**Lời giải:**

Với mỗi $k \in \mathbb{N}^*$ kí hiệu $x_1^{(k)}, x_2^{(k)}, \dots, x_n^{(k)}$ là các số nhận được sau lần thay số thứ $k$. Đặt:
$$m_k = \min\left\{x_1^{(k)}, x_2^{(k)}, \dots, x_n^{(k)}\right\}, \quad M_k = \max\left\{x_1^{(k)}, x_2^{(k)}, \dots, x_n^{(k)}\right\}, \quad k \in \mathbb{N}^*.$$

Với mỗi $k \in \mathbb{N}^*$, gọi $s_k$ là số tất cả các số có giá trị bằng $M_k$ của dãy $x_1^{(k)}, x_2^{(k)}, \dots, x_n^{(k)}$. Từ tính chất của trung bình cộng dễ dàng suy ra:
$$m_1 \le m_2 \le \dots \le m_k \le m_{k+1} \le \dots, \qquad M_1 \ge M_2 \ge \dots \ge M_k \ge M_{k+1} \ge \dots$$

Hơn nữa, dễ thấy nếu $M_k = M_{k+1}$ và $x_1^{(k)}, \dots, x_n^{(k)}$ không đồng thời bằng nhau thì $s_k > s_{k+1}$. Suy ra, nếu $x_1^{(k)}, \dots, x_n^{(k)}$ không đồng thời bằng nhau thì tồn tại $s \in \mathbb{N}^*$, $1 \le s \le s_k$, sao cho $M_k > M_{k+s}$. Do đó, nếu với mọi $k \in \mathbb{N}^*$ các số $x_1^{(k)}, \dots, x_n^{(k)}$ đều không đồng thời bằng nhau thì sẽ tồn tại dãy con $\{M_{k_i}\}_{i=1}^{\infty}$ giảm ngặt và bị chặn dưới bởi $m_1 \;(1)$.

1) Giả sử với mỗi $k \in \mathbb{N}^*$ các số $x_1^{(k)}, \dots, x_n^{(k)}$ đều nguyên. Khi đó $M_k$ nguyên với mọi $k \in \mathbb{N}^*$. Mà trong đoạn $[m_1, M_1]$ chỉ có hữu hạn số nguyên nên từ $(1)$ suy ra phải tồn tại $t \in \mathbb{N}^*$ sao cho $x_1^{(t)} = x_2^{(t)} = \dots = x_n^{(t)}$. Gọi $t_0$ là số bé nhất trong các số $t$ như vậy; hiển nhiên $t_0 \ge 1$.

Giả sử $t_0 > 1$. Khi đó:
$$\frac{x_1^{(t_0-1)} + x_2^{(t_0-1)}}{2} = \frac{x_2^{(t_0-1)} + x_3^{(t_0-1)}}{2} = \dots = \frac{x_n^{(t_0-1)} + x_1^{(t_0-1)}}{2}.$$
Suy ra:
- Nếu $n$ lẻ thì $x_1^{(t_0-1)} = x_2^{(t_0-1)} = \dots = x_n^{(t_0-1)}$, mâu thuẫn với cách chọn $t_0$.
- Nếu $n$ chẵn thì:
  $$x_1^{(t_0-1)} = x_3^{(t_0-1)} = \dots = x_{n-1}^{(t_0-1)} \;(2) \quad \text{và} \quad x_2^{(t_0-1)} = x_4^{(t_0-1)} = \dots = x_n^{(t_0-1)} \;(3).$$
  Giả sử $x_1^{(t_0-1)} \ne x_2^{(t_0-1)} \;(*)$. Với quy ước $x_i^{(0)} = x_i$ ($\forall i = \overline{1,n}$), từ $(2)$ có:
  $$\frac{x_1^{(t_0-2)} + x_2^{(t_0-2)}}{2} = \frac{x_3^{(t_0-2)} + x_4^{(t_0-2)}}{2} = \dots = \frac{x_{n-1}^{(t_0-2)} + x_n^{(t_0-2)}}{2} = x_1^{(t_0-1)},$$
  suy ra $x_1^{(t_0-2)} + x_2^{(t_0-2)} + \dots + x_n^{(t_0-2)} = n\cdot x_1^{(t_0-1)} \;(4)$ (cụ thể tổng $n/2$ cặp nên bằng $n\cdot x_1^{(t_0-1)}$). Mặt khác, từ $(3)$ tương tự ta có $x_1^{(t_0-2)} + x_2^{(t_0-2)} + \dots + x_n^{(t_0-2)} = n\cdot x_2^{(t_0-1)}$, mâu thuẫn với $(4)$ do $(*)$. Mâu thuẫn này cho $x_1^{(t_0-1)} = x_2^{(t_0-1)} = \dots = x_n^{(t_0-1)}$, trái với cách chọn $t_0$.

Tóm lại, phải có $t_0 = 1$ và từ đó suy ra:
- $x_1 = x_2 = \dots = x_n \;(5)$ nếu $n$ lẻ;
- $x_1 = x_3 = \dots = x_{n-1}$, $x_2 = x_4 = \dots = x_n$ và $x_1 \equiv x_2 \pmod{2} \;(6)$ nếu $n$ chẵn.

2) Ngược lại, dễ thấy với các số nguyên $x_1, x_2, \dots, x_n$ thỏa mãn $(5)$ nếu $n$ lẻ, hoặc thỏa mãn $(6)$ nếu $n$ chẵn, ta sẽ có $x_1^{(k)}, \dots, x_n^{(k)}$ đều là các số nguyên với mọi $k \in \mathbb{N}^*$.

*Nhận xét (Nguyễn Khắc Minh):* Hầu hết các bạn gửi bài chỉ nêu điều kiện $x_1 = x_2 = \dots = x_n$ hoặc bỏ sót điều kiện $x_1 \equiv x_2 \pmod{2}$ khi $n$ chẵn. Duy nhất bạn Phùng Sơn Lâm (12T, Phan Bội Châu, Nghệ An) có lời giải hoàn chỉnh.

---

## Bài T9/198

**Đề bài:** Cho tam giác $ABC$ nhọn. Chứng minh rằng:
$$3(R + r) < a + b + c.$$

**Lời giải:**

Ta chứng minh bất đẳng thức mạnh hơn:
$$(2 + \sqrt{2})(R + r) < a + b + c. \tag{1}$$

Ta có $(1) \Leftrightarrow \dfrac{a + b + c}{2R\left(1 + \dfrac{r}{R}\right)} > 1 + \dfrac{\sqrt{2}}{2} \Leftrightarrow \dfrac{\sin A + \sin B + \sin C}{\cos A + \cos B + \cos C} > 1 + \dfrac{\sqrt{2}}{2}$ (dùng định lí hàm sin và đẳng thức quen thuộc $\cos A + \cos B + \cos C = 1 + \dfrac{r}{R}$).

Giả sử $A$ là góc lớn nhất trong $\triangle ABC$, ta có $A \ge \dfrac{\pi}{3}$; hơn nữa $\triangle ABC$ nhọn nên $\dfrac{\pi}{3} \le A < \dfrac{\pi}{2} \;(2)$. Ta sẽ chứng minh:
$$\frac{\sin A + \sin B + \sin C}{\cos A + \cos B + \cos C} \ge \frac{\sin A + 2\cos\dfrac{A}{2}}{\cos A + 2\sin\dfrac{A}{2}}. \tag{3}$$

Thật vậy, biến đổi ở vế trái $\sin B + \sin C = 2\sin\dfrac{B+C}{2}\cos\dfrac{B-C}{2}$ và $\cos B + \cos C = 2\cos\dfrac{B+C}{2}\cos\dfrac{B-C}{2}$, sau đó thay $\sin\dfrac{B+C}{2}, \cos\dfrac{B+C}{2}$ lần lượt bằng $\cos\dfrac{A}{2}, \sin\dfrac{A}{2}$ rồi nhân chéo, rút gọn và biến đổi, được:
$$(3) \Leftrightarrow \cos\frac{3A}{2}\left(\cos\frac{B - C}{2} - 1\right) \ge 0. \tag{4}$$

Từ $(2)$ ta lại có $\dfrac{\pi}{2} \le \dfrac{3A}{2} < \dfrac{3\pi}{4}$ nên $\cos\dfrac{3A}{2} \le 0$, còn $\cos\dfrac{B-C}{2} - 1 \le 0$, do đó $(4)$ đúng, hay $(3)$ đúng.

Xét hàm số $f(x) = \dfrac{\sin x + 2\cos\dfrac{x}{2}}{\cos x + 2\sin\dfrac{x}{2}}$ xác định trên đoạn $\left[\dfrac{\pi}{3}; \dfrac{\pi}{2}\right]$, có:
$$f'(x) = \frac{-1 + \sin\dfrac{3}{2}x}{\left(\cos x + 2\sin\dfrac{x}{2}\right)^2} \le 0$$
hay $f(x)$ nghịch biến trên $\left[\dfrac{\pi}{3}; \dfrac{\pi}{2}\right]$. Vậy $f(x) > f\!\left(\dfrac{\pi}{2}\right)$ với mọi $x \in \left[\dfrac{\pi}{3}; \dfrac{\pi}{2}\right)$, hay:
$$\frac{\sin A + 2\cos\dfrac{A}{2}}{\cos A + 2\sin\dfrac{A}{2}} > 1 + \frac{\sqrt{2}}{2} \quad \forall A \in \left[\frac{\pi}{3}; \frac{\pi}{2}\right).$$

Kết hợp điều này với $(3)$, ta có $(1)$ đúng, suy ra đpcm.

*Nhận xét (Đặng Viễn):* Có 68 bạn tham gia giải, trong đó 63 bạn giải đúng. Một số bạn chứng minh cách khác như chứng minh $2(2R + r) < a + b + c$ hay dùng bất đẳng thức Trê-bư-sép cho các khoảng cách từ tâm ngoại tiếp $O$ đến ba cạnh $OI, OJ, OK$.

---

## Bài T10/198

**Đề bài:** Cho tứ diện $ABCD$, với điểm $O$ ở bên trong. Ứng với mặt $BCD$, người ta lấy điểm $O_1$ đối xứng với $O$ đối với mặt phẳng $(BCD)$ rồi kẻ qua $O_1$ mặt phẳng song song với mặt phẳng $(BCD)$. Mặt phẳng vừa kẻ tạo với mặt $BCD$ và các mặt phẳng chứa các mặt còn lại của tứ diện thành một hình chóp cụt. Đối với các mặt còn lại, người ta cũng làm tương tự và thu được thêm ba hình chóp cụt. Xác định vị trí của điểm $O$ sao cho tổng thể tích của bốn hình chóp cụt tạo thành là nhỏ nhất.

**Lời giải:**

<figure class="thtt-fig">
  <img src="{{ '/public/thtt/202/figures/fig-08-t10-198.svg' | relative_url }}" alt="Hình vẽ giải Bài T10/198 — Tứ diện ABCD và hình chóp cụt B1C1D1BCD">
  <figcaption>Hình vẽ giải Bài T10/198</figcaption>
</figure>

Gọi $B_1, C_1, D_1$ lần lượt là giao điểm của các tia $AB, AC, AD$ với mặt phẳng qua $O_1$ và song song với $(BCD)$; $I$ là giao điểm của $OO_1$ với $(BCD)$. Hạ $AH \perp (BCD)$ cắt $(BCD), (B_1C_1D_1)$ tương ứng tại các điểm $H, H_1$. Kí hiệu $V, V_1, V_2, V_3, V_4$ lần lượt là thể tích các hình tứ diện $ABCD, OBCD, OCDA, ODAB, OABC$ và $V'_1, V'_2, V'_3, V'_4$ lần lượt là thể tích các hình chóp cụt có một đáy là $BCD, CDA, DAB, ABC$.

Do các tứ diện $ABCD$ và $AB_1C_1D_1$ đồng dạng nên:
$$\frac{V + V'_1}{V} = \left(\frac{AH_1}{AH}\right)^3 = \left(\frac{AH + HH_1}{AH}\right)^3 = \left(\frac{AH + IO_1}{AH}\right)^3 = \left(1 + \frac{OI}{AH}\right)^3 = \left(1 + \frac{V_1}{V}\right)^3$$
hay $V + V'_1 = V\left(1 + \dfrac{V_1}{V}\right)^3 = V + 3V_1 + 3\dfrac{V_1^2}{V} + \dfrac{V_1^3}{V^2}$. Do đó:
$$V'_1 = 3V_1 + 3\frac{V_1^2}{V} + \frac{V_1^3}{V^2}.$$

Một cách tương tự, ta có công thức tổng quát: $V'_i = 3V_i + 3\dfrac{V_i^2}{V} + \dfrac{V_i^3}{V^2}$ ($i = 1, 2, 3, 4$). Suy ra:
$$\sum_{i=1}^4 V'_i = 3\sum_{i=1}^4 V_i + \frac{3}{V}\sum_{i=1}^4 V_i^2 + \frac{1}{V^2}\sum_{i=1}^4 V_i^3 \ge 3V + \frac{3}{V}\cdot\frac{V^2}{4} + \frac{1}{V^2}\cdot\frac{V^3}{16} = 3V + \frac{3V}{4} + \frac{V}{16} = \frac{61}{16}V.$$

Sở dĩ $V_1^2 + V_2^2 + V_3^2 + V_4^2 \ge \dfrac{V^2}{4}$ là vì theo Bunhiacôpxki–Côsi:
$$(V_1^2 + V_2^2 + V_3^2 + V_4^2)(1^2 + 1^2 + 1^2 + 1^2) \ge (V_1 + V_2 + V_3 + V_4)^2 = V^2;$$
còn $V_1^3 + V_2^3 + V_3^3 + V_4^3 \ge \dfrac{V^3}{16}$ là vì áp dụng Bunhiacôpxki–Côsi rồi tiếp bất đẳng thức Tsêbưsép:
$$V^3 = (V_1 + V_2 + V_3 + V_4)^3 \le 4(V_1^2 + V_2^2 + V_3^2 + V_4^2)(V_1 + V_2 + V_3 + V_4) \le 4\cdot 4(V_1^3 + V_2^3 + V_3^3 + V_4^3).$$

Suy ra tổng đang xét nhỏ nhất khi và chỉ khi $V_1 = V_2 = V_3 = V_4$, hay $O$ là trọng tâm tứ diện $ABCD$.

*Nhận xét (Đặng Viễn):* Có 70 bạn giải bài này và tất cả đều giải đúng.

---

## Bài L1/198

**Đề bài:** Từ cùng một điểm cách mặt đất một khoảng $h$ người ta đồng thời ném đi hai hạt theo phương nằm ngang về hai chiều ngược nhau với vận tốc tương ứng là $v_1$ và $v_2$. Chứng minh rằng khi khoảng cách hai hạt là $X = (v_1 + v_2)\sqrt{v_1 v_2}/g$ thì vectơ vận tốc của hai hạt ở thời điểm ấy sẽ vuông góc với nhau, với $g$ là gia tốc trọng trường. Bỏ qua sức cản của không khí.

**Hướng dẫn giải:**

Sau khi phân tích chuyển động của từng hạt (được ném đi theo phương nằm ngang), đi đến nhận xét: ở mọi thời điểm hai hạt đều cùng nằm trên một đường thẳng nằm ngang và khoảng cách giữa chúng ở một thời điểm $t$ bất kì sau khi ném sẽ bằng $X = v_1 t + v_2 t = (v_1 + v_2)t$. Từ đó suy ra thời điểm $t$ khi khoảng cách $X = (v_1 + v_2)\sqrt{v_1 v_2}/g$:
$$t = \frac{X}{v_1 + v_2} = \frac{\sqrt{v_1 v_2}}{g}. \tag{1}$$

Sau đó tính $\tan$ của góc $\alpha$ và góc $\beta$ mà hai vectơ vận tốc của hai hạt hợp với phương nằm ngang ($\tan\alpha = \dfrac{gt}{v_1}$, $\tan\beta = \dfrac{gt}{v_2}$); dựa vào $(1)$ suy ra $\tan\alpha = \dfrac{1}{\tan\beta}$, do đó $\alpha + \beta = 90^\circ$. Từ đó rút ra hai vectơ vận tốc vuông góc với nhau (đpcm).

*Nhận xét (Mai Oanh):* Có 58 em gửi bài giải, trong đó 53 em có lời giải đúng.

---

## Bài L2/198

**Đề bài:** Cho mạch điện như hình vẽ, trong đó $\dfrac{R_1}{R_2} = \dfrac{R_3}{R_4}$.
a) Chứng minh rằng cường độ dòng điện chạy qua nguồn $(E_1, r_1)$ không phụ thuộc vào suất điện động và điện trở trong của nguồn $(E_2, r_2)$.
b) Viết biểu thức tính công suất tiêu thụ tổng cộng trên bốn điện trở $R_1, R_2, R_3$ và $R_4$.

**Lời giải:**

<figure class="thtt-fig">
  <img src="{{ '/public/thtt/202/figures/fig-09-l2-198.svg' | relative_url }}" alt="Sơ đồ mạch điện Bài L2/198">
  <figcaption>Sơ đồ mạch điện Bài L2/198</figcaption>
</figure>

a) Dòng điện trong các đoạn mạch được kí hiệu và tính theo chiều vẽ trên hình. Ta có $I_2 = I_1 + I'$ và $I_4 = I_3 - I'$:
$$U_{AB} = U_{AM} + U_{MB} = R_1 I_1 + R_2 I_2 = R_1 I_1 + R_2(I_1 + I'), \tag{1}$$
$$U_{AB} = U_{AN} + U_{NB} = R_3 I_3 + R_4 I_4 = R_3 I_3 + R_4(I_3 - I'). \tag{2}$$

Nhân $(1)$ với $R_3 + R_4$ và nhân $(2)$ với $R_1 + R_2$, sau đó cộng lại ta được:
$$(R_1 + R_2 + R_3 + R_4)U_{AB} = (R_1 + R_2)(R_3 + R_4)(I_1 + I_3) + (R_2 R_3 - R_1 R_4)I'.$$

Theo giả thiết $R_2 R_3 - R_1 R_4 = 0$, do đó (vì $I_1 + I_3 = I$):
$$U_{AB} = \frac{(R_1 + R_2)(R_3 + R_4)}{R_1 + R_2 + R_3 + R_4}I.$$

Mặt khác $U_{AB} = E_1 - r_1 I$. Do đó suy ra:
$$I = \frac{E_1}{\dfrac{(R_1 + R_2)(R_3 + R_4)}{R_1 + R_2 + R_3 + R_4} + r_1}.$$
Như vậy dòng điện qua nguồn $(E_1, r_1)$ không phụ thuộc vào $E_2$ và $r_2$.

b) Từ giả thiết $\dfrac{R_1}{R_2} = \dfrac{R_3}{R_4}$ suy ra $\dfrac{R_1}{R_3} = \dfrac{R_2}{R_4}$, do đó tương tự ta lại có:
$$I' = \frac{E_2}{\dfrac{(R_1 + R_3)(R_2 + R_4)}{R_1 + R_2 + R_3 + R_4} + r_2}.$$

Như vậy công suất tổng cộng tỏa ra trên bốn điện trở $R_1, R_2, R_3, R_4$ là $P = E_1 I + E_2 I' - r_1 I^2 - r_2 I'^2$. Thay các biểu thức đã tìm của $I$ và $I'$ ta được:
$$P = \frac{E_1^2}{\left[\dfrac{(R_1 + R_2)(R_3 + R_4)}{R_1 + R_2 + R_3 + R_4} + r_1\right]^2}\cdot\frac{(R_1 + R_2)(R_3 + R_4)}{R_1 + R_2 + R_3 + R_4} + \frac{E_2^2}{\left[\dfrac{(R_1 + R_3)(R_2 + R_4)}{R_1 + R_2 + R_3 + R_4} + r_2\right]^2}\cdot\frac{(R_1 + R_3)(R_2 + R_4)}{R_1 + R_2 + R_3 + R_4}.$$

*Nhận xét (Mai Tùng):* Có 11 em đã gửi bài giải, trong đó có 2 em có lời giải đúng là Trương Hàm Yêng (Cần Thơ) và Vũ Thị Bích Hà (Thái Bình).
