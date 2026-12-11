---
layout: thtt_article
title: "Hình Von Koch trong không gian ba chiều"
slug: "02-hinh-von-koch-trong-khong-gian-ba-chieu"
section: "Dành cho Trung học cơ sở"
author: "Trương Công Thành"
issue: 330
month: "12"
year: 2004
magazine_pages: "1–3"
pages: "1–3"
lang: vi
permalink: /thtt/330/02-hinh-von-koch-trong-khong-gian-ba-chieu/
---

<figure class="thtt-fig">
  <img src="{{ '/public/thtt/330/photos/banner-thcs.webp' | relative_url }}" alt="Chuyên mục Dành cho Trung học cơ sở">
</figure>

*TRƯƠNG CÔNG THÀNH (NXB Giáo dục)*

Trong tạp chí THTT số 329 tháng 11.2004 đã giới thiệu về một mô hình của hình học Fractal là Bông tuyết Vôn–Cốc (Von Koch) xuất phát từ hình tam giác đều. Điều bất ngờ ở ví dụ này là có thể xây dựng một dãy các hình $\mathcal{H}_1, \mathcal{H}_2, \mathcal{H}_3, \dots, \mathcal{H}_n, \dots$ sao cho diện tích của các hình đó tăng dần nhưng không vượt quá một đơn vị diện tích, còn số cạnh và chu vi của chúng tăng dần đến vô hạn. Trong bài này bằng cách tương tự, ta cũng xây dựng một dãy các hình trong không gian ba chiều, xuất phát từ hình tứ diện đều.

<figure class="thtt-fig">
  <img src="{{ '/public/thtt/330/figures/von-koch-3d-hinh-1.svg' | relative_url }}" alt="Hình 1 — Tứ diện đều ABCD">
  <figcaption>Hình 1</figcaption>
</figure>

- Xét hình $\mathcal{H}_1$ là tứ diện đều $ABCD$ có $6$ cạnh với độ dài đều bằng $1$ và $4$ mặt, mỗi mặt là một tam giác đều (hình 1).

Diện tích toàn phần của hình $\mathcal{H}_1$ là $S_1 = 4 S_\Delta = 4 \cdot \frac{1}{2} \cdot \frac{\sqrt{3}}{2} \cdot 1 = \sqrt{3}$.

Thể tích của hình $\mathcal{H}_1$ là

$$V_1 = \frac{1}{3} S_\Delta \cdot h = \frac{1}{3} \cdot \frac{\sqrt{3}}{4} \cdot \frac{\sqrt{6}}{3} = \frac{\sqrt{2}}{12}.$$

- Chia mỗi mặt tam giác của hình $\mathcal{H}$ ra thành bốn phần (bốn tam giác nhỏ bằng nhau) theo các đường trung bình của tam giác ban đầu, lấy tam giác nằm giữa và về phía ngoài của hình $\mathcal{H}$ dựng hình tứ diện đều (hình chóp nhỏ) với đáy là tam giác nằm giữa rồi bỏ đi tam giác nằm giữa đó ta được hình mới.

Chẳng hạn đối với mặt $ABC$ của hình $\mathcal{H}_1$ (hình 1) thì tam giác nằm giữa là $GEF$, còn 3 tam giác không nằm giữa là $AEF, BEG, CFG$, ta dựng hình tứ diện đều đáy là $GEF$. Quy tắc biến đổi hình $\mathcal{H}$ nói trên gọi là *quy tắc sinh*.

Khi dựng thêm hình chóp với đáy $GEF$ trên một mặt $ABC$ của hình $\mathcal{H}$ thì từ $1$ mặt $ABC$ của hình $\mathcal{H}$ sẽ có $6$ mặt của hình mới, đó là $3$ mặt tam giác nhỏ không nằm giữa của mặt $ABC$ và $3$ mặt tam giác của hình chóp mới dựng nằm về phía ngoài hình $\mathcal{H}$. Do đó nếu hình $\mathcal{H}$ gồm $m$ mặt tam giác thì hình mới có $6m$ mặt. Vì mỗi hình chóp chỉ tính $3$ mặt chung đỉnh về phía ngoài của hình $\mathcal{H}$ nên nếu hình $\mathcal{H}$ có $h$ hình chóp thì $\mathcal{H}$ có $m = 3h$ mặt, và hình mới dựng có $\frac{6m}{3} = 2m = 6h$ hình chóp.

- Áp dụng quy tắc sinh đối với hình tứ diện đều $\mathcal{H}_1$ (hình 1) ta được hình $\mathcal{H}_2$ có $6 \cdot 4 = 24$ mặt và $2 \cdot 4 = 8$ hình chóp (hình 2).

<figure class="thtt-fig">
  <img src="{{ '/public/thtt/330/figures/von-koch-3d-hinh-2.svg' | relative_url }}" alt="Hình 2 — Hình H2 (24 mặt, 8 hình chóp)">
  <figcaption>Hình 2</figcaption>
</figure>

Do $4$ mặt tam giác có diện tích $S_1$ ta bỏ đi $4$ tam giác nằm giữa có diện tích là $\frac{1}{4} S_1$ và thêm $6$ tam giác với diện tích như thế ($6$ mặt mới) nên diện tích toàn phần của hình $\mathcal{H}_2$ là

$$S_2 = S_1 \cdot \frac{6}{4} = S_1 \cdot \frac{3}{2} = \frac{3\sqrt{3}}{2}.$$

Mỗi hình chóp ở hình $\mathcal{H}_2$ có diện tích đáy bằng $\frac{1}{4}$ diện tích một mặt của hình $\mathcal{H}_1$ và chiều cao bằng $\frac{1}{2}$ chiều cao hình $\mathcal{H}_1$ nên thể tích một hình chóp bằng $\frac{1}{8}$ thể tích hình chóp có đáy là một mặt của hình $\mathcal{H}_1$. Hình $\mathcal{H}_1$ có $4$ mặt nên hình $\mathcal{H}_2$ có $8$ hình chóp, trong đó có $4$ hình chóp mới dựng, do đó thể tích hình $\mathcal{H}_2$ là

$$V_2 = V_1 + 4 \cdot \frac{1}{8} V_1 = \frac{\sqrt{2}}{12} + \frac{\sqrt{2}}{12} \cdot 4 \cdot \frac{1}{8}.$$

- Thực hiện quy tắc sinh đối với hình $\mathcal{H}_2$ ta được hình $\mathcal{H}_3$ (hình 3) có $6(6 \cdot 4) = 6^2 \cdot 4 = 144$ mặt và $6 \cdot 8 = 48$ hình chóp, trong đó có $3 \cdot 8 = 24$ hình chóp mới dựng. Từ đó tính được

$$S_3 = S_2 \cdot \frac{3}{2} = \sqrt{3}\left(\frac{3}{2}\right)^2 = \frac{9\sqrt{3}}{4}, \qquad V_3 = V_2 + 6 \cdot 4 \cdot \frac{1}{8} v_2 = \frac{\sqrt{2}}{12} + \frac{\sqrt{2}}{12} \cdot 4 \cdot \frac{1}{8} + \frac{\sqrt{2}}{12} \cdot 4 \cdot 6 \cdot \left(\frac{1}{8}\right)^2$$

trong đó $v_2$ là thể tích hình chóp của hình $\mathcal{H}_2$.

<figure class="thtt-fig">
  <img src="{{ '/public/thtt/330/figures/von-koch-3d-hinh-3.svg' | relative_url }}" alt="Hình 3 — Hình H3 (144 mặt)">
  <figcaption>Hình 3</figcaption>
</figure>

- Thực hiện quy tắc sinh đối với hình $\mathcal{H}_3$ ta được hình $\mathcal{H}_4$ (hình 4) có $6^3 \cdot 4 = 864$ mặt và $6 \cdot 6 \cdot 8 = 288$ hình chóp, trong đó có $3 \cdot 6 \cdot 8 = 144$ hình chóp mới dựng. Từ đó tính được

$$S_4 = S_3 \cdot \frac{3}{2} = \sqrt{3}\left(\frac{3}{2}\right)^3 = \frac{27\sqrt{3}}{8}, \qquad V_4 = V_3 + 6 \cdot 24 \cdot \frac{1}{8} v_3 = \frac{\sqrt{2}}{12} + \frac{\sqrt{2}}{12} \cdot 4 \cdot \frac{1}{8} + \frac{\sqrt{2}}{12} \cdot 4 \cdot 6 \cdot \left(\frac{1}{8}\right)^2 + \frac{\sqrt{2}}{12} \cdot 4 \cdot 6^2 \cdot \left(\frac{1}{8}\right)^3$$

trong đó $v_3$ là thể tích hình chóp của $\mathcal{H}_3$.

<figure class="thtt-fig">
  <img src="{{ '/public/thtt/330/figures/von-koch-3d-hinh-4.svg' | relative_url }}" alt="Hình 4 — Hình H4 (864 mặt)">
  <figcaption>Hình 4</figcaption>
</figure>

- **Tổng quát hóa:** sau $n - 1$ ($n \ge 2$) lần thực hiện quy tắc sinh ta được hình $\mathcal{H}_n$ có $6^{n-1} \cdot 4$ mặt, $6^{n-2} \cdot 8$ hình chóp và

$$S_n = S_{n-1} \cdot \frac{3}{2} = \sqrt{3}\left(\frac{3}{2}\right)^{n-1}, \qquad V_n = V_{n-1} + 6^{n-2} \cdot 4 v_{n-1}$$

trong đó $v_{n-1}$ là thể tích hình chóp của hình $\mathcal{H}_{n-1}$.

$$\begin{aligned}
V_n &= \frac{\sqrt{2}}{12}\left[1 + 4 \cdot \frac{1}{8} + 4 \cdot 6 \cdot \left(\frac{1}{8}\right)^2 + 4 \cdot 6^2 \cdot \left(\frac{1}{8}\right)^3 + \dots + 4 \cdot 6^{n-2} \cdot \left(\frac{1}{8}\right)^{n-1}\right] \\
&= \frac{\sqrt{2}}{12}\left[1 + \frac{1}{2} + \frac{1}{2} \cdot \frac{3}{4} + \frac{1}{2}\left(\frac{3}{4}\right)^2 + \dots + \frac{1}{2}\left(\frac{3}{4}\right)^{n-2}\right].
\end{aligned}$$

Áp dụng công thức $a(1 + q + q^2 + \dots + q^n) = a \cdot \frac{1 - q^{n+1}}{1 - q}$ với $q = \frac{3}{4} < 1$ rồi cho $n$ dần tới vô hạn được

$$V = \frac{\sqrt{2}}{12}\left(1 + \frac{\dfrac{1}{2}}{1 - \dfrac{3}{4}}\right) = \frac{\sqrt{2}}{12}\left(1 + \frac{1}{2} \cdot \frac{4}{1}\right) = \frac{\sqrt{2}}{4} < 0{,}354.$$

Chú ý rằng nếu ta dựng hình lập phương có cạnh bằng $\frac{\sqrt{2}}{2}$ (đơn vị dài) thì đường chéo của các mặt bên có độ dài $1$ (đvd) và hình tứ diện $ABCD$ ở hình 5 bằng đúng hình $\mathcal{H}_1$. Lúc đó thể tích hình lập phương là $\left(\frac{\sqrt{2}}{2}\right)^3 = \frac{\sqrt{2}}{4}$, nghĩa là thể tích hình $\mathcal{H}_n$ với $n$ lớn tùy ý không vượt quá thể tích hình lập phương này.

<figure class="thtt-fig">
  <img src="{{ '/public/thtt/330/figures/von-koch-3d-hinh-5.svg' | relative_url }}" alt="Hình 5 — Tứ diện ABCD nội tiếp hình lập phương cạnh căn 2 trên 2">
  <figcaption>Hình 5</figcaption>
</figure>

### Bài tập tự luyện

Cuối cùng xin nêu hai bài tập để bạn đọc tự suy nghĩ và phát hiện thêm khi thực hiện quy tắc sinh cho các hình.

**Bài 1.** Cho hình vuông $ABCD$. Chia mỗi cạnh hình vuông thành $4$ đoạn có độ dài bằng nhau $AA_1 = A_1A_2 = A_2A_3 = A_3B = BB_1 = B_1B_2 = B_2B_3 = B_3C = CC_1 = C_1C_2 = C_2C_3 = C_3D = DD_1 = D_1D_2 = D_2D_3 = D_3A$. Dựng hình vuông cạnh $A_1A_2$ về phía ngoài $ABCD$ và dựng hình vuông cạnh $A_2A_3$ vào phía trong $ABCD$ rồi xóa cạnh $A_1A_2$ và $A_2A_3$. Làm tương tự như thế đối với ba cạnh còn lại. Thực hiện quy tắc sinh này nhiều lần ta được dãy các hình gọi là các *hòn đảo Min-côp-xki (Minkowski)* có diện tích bằng diện tích $ABCD$ nhưng chu vi tăng lên vô hạn.

**Bài 2.** Cho hình lập phương $ABCDA'B'C'D'$. Chia mỗi mặt hình vuông thành $9$ hình vuông nhỏ bằng nhau (cạnh bằng $AB/3$), lấy hình vuông nhỏ nằm giữa rồi dựng một hình lập phương có đáy là hình vuông nhỏ nằm giữa đó về phía ngoài hình lập phương đang xét và bỏ hình vuông nhỏ nằm giữa đó. Thực hiện quy tắc sinh này $n$ lần ta được hình đa diện có số mặt và diện tích toàn phần tăng mãi nhưng thể tích không vượt quá thể tích hình cầu ngoại tiếp hình lập phương ban đầu.
