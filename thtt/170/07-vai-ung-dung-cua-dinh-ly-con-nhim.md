---
layout: thtt_article
title: "Vài ứng dụng của định lý «con nhím»"
slug: "07-vai-ung-dung-cua-dinh-ly-con-nhim"
section: "Tìm hiểu sâu thêm"
author: "Lưu Hùng"
issue: 170
month: "11–12"
year: 1989
magazine_pages: "14–16"
lang: vi
permalink: /thtt/170/07-vai-ung-dung-cua-dinh-ly-con-nhim/
---

Trước hết xin giới thiệu với bạn đọc một định lý về tứ diện được phát biểu như sau:

> «Cho tứ diện $A_1A_2A_3A_4$. Gọi $S_i$ là diện tích mặt đối diện đỉnh $A_i$ và $\vec{e}_i$ là véc tơ đơn vị vuông góc với mặt đối diện đỉnh $A_i$ và hướng ra phía ngoài tứ diện ($i = 1, 2, 3, 4$). Ta có:
>
> $$\sum_{i=1}^{4} S_i \vec{e}_i = \vec{0}. \tag{1}$$
> »

Vì các véc tơ $\vec{e}_i$ có tính chất như trên nên người ta còn gọi đây là *định lý «con nhím»*.

<figure class="thtt-fig">
  <img src="{{ '/public/thtt/170/figures/fig-07-h1.svg' | relative_url }}" alt="Hình vẽ minh họa định lý con nhím trên tứ diện A1A2A3A4">
  <figcaption>Hình vẽ minh họa chứng minh định lý «con nhím»</figcaption>
</figure>

*Chứng minh.*

- Đặt vế trái của (1) là $\vec{V}$. Ta sẽ chứng minh $\vec{V} \perp$ mặt phẳng $[A_2A_3A_4]$.
- Thật vậy chú ý rằng: $\vec{e}_1$ vuông góc với $\overrightarrow{A_2A_3}$; $\vec{e}_2, \vec{e}_4$ vuông góc với $\overrightarrow{A_1A_3}$; $\vec{e}_3, \vec{e}_4$ vuông góc với $\overrightarrow{A_1A_2}$. Sẽ có:

$$\begin{aligned}
\vec{V} \cdot \overrightarrow{A_2A_3} &= (S_2\vec{e}_2 + S_3\vec{e}_3 + S_4\vec{e}_4)(\overrightarrow{A_1A_3} - \overrightarrow{A_1A_2}) \\
&= S_3\vec{e}_3 \cdot \overrightarrow{A_1A_3} - S_2\vec{e}_2 \cdot \overrightarrow{A_1A_2}.
\end{aligned}$$

- Gọi $\alpha$ là góc tạo bởi cạnh $A_1A_2$ và mặt phẳng $[A_1A_3A_4]$, ta có góc $(\vec{e}_2, \overrightarrow{A_1A_2}) = \pi/2 + \alpha$. Vậy:

$$\begin{aligned}
S_2 \cdot \vec{e}_2 \cdot \overrightarrow{A_1A_2} &= S_2 \cdot A_1A_2 \cdot \cos(\vec{e}_2, \overrightarrow{A_1A_2}) \\
&= S_2 \cdot A_1A_2 \cdot \cos(\pi/2 + \alpha) \\
&= -S_2 \cdot A_1A_2 \cdot \sin\alpha = -S_2 \cdot A_2H_2 = -3V
\end{aligned}$$

(trong đó $V$ là thể tích của tứ diện $A_1A_2A_3A_4$).

Tương tự ta cũng có: $S_3\vec{e}_3 \cdot \overrightarrow{A_1A_3} = -3V$.

Vậy: $\vec{V} \cdot \overrightarrow{A_2A_3} = -3V - (-3V) = 0$ nghĩa là $\vec{V}$ vuông góc với $\overrightarrow{A_2A_3}$.

Tương tự cũng chứng minh được $\vec{V}$ vuông góc với $\overrightarrow{A_2A_4}$ suy ra $\vec{V}$ vuông góc với mặt phẳng $[A_2A_3A_4]$.

Bằng lập luận tương tự ta chứng minh được rằng: $\vec{V}$ vuông góc với cả $3$ mặt phẳng còn lại của tứ diện.

Điều đó chỉ có thể xảy ra khi

$$\vec{V} = \sum_{i=1}^{4} S_i \vec{e}_i = \vec{0} \quad (\text{đpcm}).$$

Sau đây ta sẽ áp dụng định lý để tìm lại một số tính chất của tứ diện.

## 1. Định lý hàm số côsin và một vài tính chất của tứ diện thường

**Mệnh đề 1.** Trong khối tứ diện

$$S_1^2 = S_2^2 + S_3^2 + S_4^2 - 2S_2S_3\cos\alpha_{23} - 2S_2S_4\cos\alpha_{24} - 2S_3S_4\cos\alpha_{34}$$

(trong đó $S_i$ là diện tích mặt thứ $i$ còn $\alpha_{ij}$ là nhị diện trong tạo bởi các mặt thứ $i$ và $j$).

Bài «Công thức Côsin» (THTT 3–1976) đã nêu một cách tìm ra công thức này. Ở đây áp dụng (1) ta có lời giải ngắn gọn như sau:

- Viết (1) dưới dạng $S_1\vec{e}_1 = -S_2\vec{e}_2 - S_3\vec{e}_3 - S_4\vec{e}_4$.
- Sau khi bình phương 2 vế và để ý rằng $\cos(\vec{e}_i, \vec{e}_j) = -\cos\alpha_{ij}\; (i \ne j)$ ta có ngay công thức.

**Mệnh đề 2.** Với ký hiệu $\alpha_{ij}$ như trên, gọi $h_i$ là các đường cao của tứ diện hạ từ đỉnh $A_i$ xuống mặt đối diện. Ta có:

a) $\dfrac{1}{h_1} = \dfrac{\cos\alpha_{12}}{h_2} + \dfrac{\cos\alpha_{13}}{h_3} + \dfrac{\cos\alpha_{14}}{h_4}. \tag{2}$

b) $\dfrac{1}{h_1^2} + \dfrac{1}{h_2^2} - 2\dfrac{\cos\alpha_{12}}{h_1h_2} = \dfrac{1}{h_3^2} + \dfrac{1}{h_4^2} - 2\dfrac{\cos\alpha_{34}}{h_3h_4}. \tag{3}$

*Chứng minh.* Viết (1) dưới dạng $S_1\vec{e}_1 = -S_2\vec{e}_2 - S_3\vec{e}_3 - S_4\vec{e}_4$. Lấy tích vô hướng cả hai vế với $\vec{e}_1$, chú ý rằng với $i \ne j$ thì $\cos(\vec{e}_i, \vec{e}_j) = -\cos\alpha_{ij}$. Ta có:

$$S_1 = S_2\cos\alpha_{12} + S_3\cos\alpha_{13} + S_4\cos\alpha_{14}. \tag{4}$$

Trong (4) thay $S_i = 3V / h_i$ ($V$ là thể tích tứ diện $A_1A_2A_3A_4$) (5) rồi chia cả hai vế cho $3V$ ta được (2).

Lại viết (1) dưới dạng $S_1\vec{e}_1 + S_2\vec{e}_2 = -S_3\vec{e}_3 - S_4\vec{e}_4$, bình phương hai vế rồi sử dụng (5) ta có ngay (3).

## 2. Các hệ thức trong tứ diện có góc tam diện ba mặt vuông

**Mệnh đề 3.** Trong tứ diện có tam diện 3 mặt vuông. Nếu $S_1$ là diện tích «mặt huyền», $S_2, S_3, S_4$ là diện tích các «mặt vuông», $S'_2, S'_3, S'_4$ lần lượt là diện tích hình chiếu của $S_2, S_3, S_4$ lên «mặt huyền» thì

$$S_1^2 = S_2^2 + S_3^2 + S_4^2, \tag{6}$$

$$\left.\begin{aligned}
S_2^2 &= S_1 S'_2, \\
S_3^2 &= S_1 S'_3, \\
S_4^2 &= S_1 S'_4.
\end{aligned}\right\} \tag{7}$$

*Chứng minh.* Viết (1) dưới dạng $S_1\vec{e}_1 = -S_2\vec{e}_2 - S_3\vec{e}_3 - S_4\vec{e}_4$, bình phương hai vế, chú ý rằng $\vec{e}_2, \vec{e}_3, \vec{e}_4$ từng đôi vuông góc nên $\vec{e}_2\vec{e}_3 = \vec{e}_2\vec{e}_4 = \vec{e}_3\vec{e}_4 = 0$, từ đó suy ra (6).

Để chứng minh (7) ta viết (1) dưới dạng $S_1\vec{e}_1 + S_2\vec{e}_2 = -S_3\vec{e}_3 - S_4\vec{e}_4$, bình phương hai vế, thay $\vec{e}_3 \cdot \vec{e}_4 = 0$, ta có:

$$\begin{aligned}
S_1^2 + S_2^2 + 2S_1S_2\vec{e}_1\vec{e}_2 &= S_3^2 + S_4^2 \\
\implies 2S_2^2 = (S_2^2 + S_3^2 + S_4^2) - S_1^2 + 2S_1S_2\cos\alpha_{12}.
\end{aligned}$$

Vậy $S_2^2 = S_1 \cdot S_2\cos\alpha_{12} = S_1 \cdot S'_2$.

Một cách tương tự ta suy ra các công thức cho $S_3^2$ và $S_4^2$.

## 3. Các điều kiện tương đương của tứ diện gần đều

**Mệnh đề 4.** Cần và đủ để một tứ diện có các mặt tương đương là tổng các véc tơ đơn vị lần lượt vuông góc với các mặt và hướng ra phía ngoài bằng $\vec{0}$.

*Chứng minh.*

- *Điều kiện cần:* Trong (1) thay $S_1 = S_2 = S_3 = S_4$ có:

$$S_1(\vec{e}_1 + \vec{e}_2 + \vec{e}_3 + \vec{e}_4) = \vec{0} \quad \text{mà } S_1 \ne 0 \implies \vec{e}_1 + \vec{e}_2 + \vec{e}_3 + \vec{e}_4 = \vec{0}.$$

- *Điều kiện đủ:* Viết (1) dạng:

$$\vec{e}_4 = -\frac{S_1}{S_4}\vec{e}_1 - \frac{S_2}{S_4}\vec{e}_2 - \frac{S_3}{S_4}\vec{e}_3.$$

Viết giả thiết dạng $\vec{e}_4 = -\vec{e}_1 - \vec{e}_2 - \vec{e}_3$. Hệ $\{\vec{e}_1, \vec{e}_2, \vec{e}_3\}$ độc lập tuyến tính suy ra

$$\frac{S_1}{S_4} = \frac{S_2}{S_4} = \frac{S_3}{S_4} = 1.$$

Vậy $S_1 = S_2 = S_3 = S_4$ (đpcm).

Từ kết quả này nếu gọi $T$ là tổng tất cả các côsin của các nhị diện trong của tứ diện và sử dụng hệ thức

$$\left(\sum_{i=1}^{4} \vec{e}_i\right)^2 = 4 - 2T$$

suy ra ngay kết quả sau:

**Mệnh đề 5.** «Cần và đủ để các mặt của tứ diện tương đương là tổng tất cả các côsin của các nhị diện trong của tứ diện bằng $2$».

## 4. Một tính chất của tứ diện trực tâm

**Mệnh đề 6.** Trong tứ diện trực tâm $A_1A_2A_3A_4$ (có các đường cao đồng quy ở $O$) thì

$$\sum_{i=1}^{4} V_i \overrightarrow{OA_i} = \vec{0}$$

(trong đó $V_i$ là thể tích của hình chóp tam giác đỉnh $O$, đáy là mặt đối diện đỉnh $A_i$ của tứ diện).

*Chứng minh.*

- Kẻ các đường cao $A_iH_i$ của tứ diện cắt nhau ở $O$.
- Chú ý rằng trong tứ diện trực tâm ta có $OH_1 \cdot OA_1 = OH_2 \cdot OA_2 = OH_3 \cdot OA_3 = OH_4 \cdot OA_4$. Vậy từ (1) suy ra:

$$\sum_{i=1}^{4} \frac{1}{3} S_i \cdot OH_i \cdot OA_i \cdot \vec{e}_i = \vec{0}. \tag{8}$$

Thay $\dfrac{1}{3}S_i \cdot OH_i = V_i$ và $OA_i \cdot \vec{e}_i = -\overrightarrow{OA_i}$ vào (8) ta có

$$\sum_{i=1}^{4} (-V_i \overrightarrow{OA_i}) = \vec{0} \qquad \text{hay} \qquad \sum_{i=1}^{4} V_i \overrightarrow{OA_i} = \vec{0} \quad (\text{đpcm}).$$

Cuối cùng mệnh đề 6 gợi ý cho ta mở rộng kết quả này cho tứ diện thường với $O$ là một điểm bất kỳ trong tứ diện.

**Mệnh đề 7.** Cho tứ diện bất kỳ $A_1A_2A_3A_4$, $O$ là một điểm tùy ý trong tứ diện thì

$$\sum_{i=1}^{4} V_i \cdot \overrightarrow{OA_i} = \vec{0}$$

trong đó $V_i$ là thể tích hình chóp tam giác đỉnh $O$ đáy là mặt đối diện đỉnh $A_i$ của tứ diện.

## Bài tập luyện tập

Sau đây xin nêu một vài bài tập giúp bạn đọc luyện tập thêm về định lý «con nhím»:

1. Phát biểu và chứng minh bài toán nêu trên trong hình học phẳng. Đặc biệt hóa vị trí điểm $O$ trùng trực tâm tam giác để có bài toán 6. Từ đó suy ra định lý «con nhím» trong hình học phẳng.

2. Dùng định lý «con nhím» trong hình học phẳng để chứng minh định lý hàm số côsin trong tam giác và tìm lại các hệ thức trong tam giác vuông.

3. Giải bài toán sau bằng định lý «con nhím»: «Cho $\triangle ABC$, trên các cạnh $AB, BC$ dựng cùng ra phía ngoài (hoặc cùng vào phía trong) hai hình vuông $ABB_1B_2$ và $ACC_1C_2$. Chứng minh rằng đường trung tuyến của $\triangle AB_2C_2$ kẻ từ $A$ là đường cao của $\triangle ABC$».

4. Chứng minh định lý «con nhím» trong đa giác lồi bằng cách chia đa giác thành các tam giác rồi dùng kết quả này chứng minh định lý «con nhím» trong lăng trụ đa giác.

5. Chứng minh rằng tổng tất cả các góc nhị diện trong của một tứ diện lớn hơn $2\pi$ và nhỏ hơn $3\pi$.

6. Chứng minh rằng trong tứ diện bất kỳ, gọi $h_i$ là đường cao của tứ diện hạ từ đỉnh $A_i$ xuống mặt đối diện, $\alpha_{ij}$ là các góc nhị diện trong tạo bởi mặt $i$ và $j$ thì ta có:

$$\frac{1}{2}\left(\frac{1}{h_1^2} + \frac{1}{h_2^2} + \frac{1}{h_3^2} + \frac{1}{h_4^2}\right) = \frac{\cos\alpha_{12}}{h_1h_2} + \frac{\cos\alpha_{13}}{h_1h_3} + \frac{\cos\alpha_{14}}{h_1h_4} + \frac{\cos\alpha_{23}}{h_2h_3} + \frac{\cos\alpha_{24}}{h_2h_4} + \frac{\cos\alpha_{34}}{h_3h_4}.$$
