---
layout: thtt_article
title: "Ứng dụng tính chất tâm tỉ cự"
slug: "08-ung-dung-tinh-chat-tam-ti-cu"
section: "Chuyên đề toán học"
author: "Quách Giang (Ninh Bình)"
issue: 244
month: "10"
year: 1997
magazine_pages: "Bìa 3–Bìa 4, 12"
pages: "Bìa 3–Bìa 4, 12"
lang: vi
permalink: /thtt/244/08-ung-dung-tinh-chat-tam-ti-cu/
---

Bài viết này nêu việc ứng dụng một tính chất Tâm tỉ cự của hệ điểm để giải một số bài toán hình học phẳng cũng như không gian.

## 1. Mệnh đề

Giả sử $A_i$ ($i = 1, 2, \dots, n$) là hệ $n$ điểm trong không gian có tính chất sau: tồn tại một điểm $O$ và $n$ số thực dương $k_1, k_2, \dots, k_n$ sao cho:

a) $\displaystyle\sum_{i=1}^n k_i\cdot \overrightarrow{OA_i} = \vec{0}$ $(*)$,

b) $OA_i = R$ ($i = 1, 2, \dots, n$).

Thì với mọi điểm $M$ trong không gian ta có:
$$\sum_{i=1}^n k_i\cdot MA_i \ge \left(\sum_{i=1}^n k_i\right)\cdot R. \qquad (1)$$
Dấu bằng xảy ra khi và chỉ khi $M \equiv O$.

**Chứng minh:** Vì $OA_i = R$ và $k_i > 0$ nên ta có:
$$k_i\cdot MA_i = \frac{1}{R}\cdot k_i\cdot |\overrightarrow{MA_i}|\cdot |\overrightarrow{OA_i}| \ge \frac{1}{R}\cdot k_i\cdot \overrightarrow{MA_i}\cdot \overrightarrow{OA_i} = \frac{1}{R}\cdot k_i\cdot (\overrightarrow{MO} + \overrightarrow{OA_i})\cdot \overrightarrow{OA_i} = \frac{1}{R}\cdot \overrightarrow{MO}\cdot k_i\overrightarrow{OA_i} + k_i R \qquad (i = 1, 2, \dots, n). \qquad (2)$$

Từ $(2)$ ta có:
$$\sum_{i=1}^n k_i\cdot MA_i \ge \frac{1}{R}\cdot \overrightarrow{MO}\cdot \left(\sum_{i=1}^n k_i\overrightarrow{OA_i}\right) + \left(\sum_{i=1}^n k_i\right)R. \qquad (3)$$

Từ tính chất a) và $(3) \Rightarrow (1)$ đúng. Dấu "$=$" trong $(1)$ xảy ra khi và chỉ khi $\overrightarrow{MA_i}$ song song cùng chiều với $\overrightarrow{OA_i}$ với mọi $i = 1, 2, \dots, n \Leftrightarrow M \equiv O$ (đpcm).

## 2. Áp dụng

Từ mệnh đề trên ta giải được một lớp các bài toán hình học mà việc sử dụng phương pháp tổng hợp để giải các bài toán này nhiều khi hết sức khó khăn. Sau đây là một số ví dụ.

### Ví dụ 1
Cho tứ diện gần đều $ABCD$. Gọi $a, b, c$ là độ dài các cặp cạnh đối diện. Chứng minh rằng:
$$MA + MB + MC + MD \ge \sqrt{2(a^2 + b^2 + c^2)}.$$

**Giải:** Vì $ABCD$ là tứ diện gần đều nên trọng tâm của tứ diện trùng tâm $O$ của mặt cầu ngoại tiếp tứ diện, nghĩa là ta có:
$$\overrightarrow{OA} + \overrightarrow{OB} + \overrightarrow{OC} + \overrightarrow{OD} = \vec{0}, \qquad OA = OB = OC = OD = R,$$
nên áp dụng mệnh đề trên ta có:
$$MA + MB + MC + MD \ge 4R. \qquad (4)$$
Dấu "$=$" xảy ra $\Leftrightarrow M \equiv O$. Dễ dàng tính được:
$$R = \frac{1}{2}\sqrt{\frac{a^2 + b^2 + c^2}{2}}. \qquad (5)$$
Từ $(4)$ và $(5)$ ta có điều phải chứng minh. Bài toán này nếu dùng phương pháp tổng hợp để giải sẽ rất vất vả.

### Ví dụ 2
Trong mặt phẳng cho đa giác $A_1A_2\dots A_n$ ngoại tiếp đường tròn tâm $O$ bán kính $r$, cạnh $A_iA_{i+1}$ tiếp xúc với đường tròn tại $B_i$ ($i = 1, 2, \dots, n;\; A_{n+1} = A_1$). Chứng minh rằng:
$$\sum_{i=1}^n A_iA_{i+1}\cdot MB_i \ge 2nr^2\tan\frac{\pi}{n}$$
với mọi điểm $M$ trong không gian.

**Giải:** Đặt $\vec{V} = \displaystyle\sum_{i=1}^n A_iA_{i+1}\cdot \overrightarrow{OB_i}$. Gọi $Q_O$ là phép quay tâm $O$ với góc quay $-90^\circ$. Dễ dàng thấy rằng $Q_O(A_iA_{i+1}\cdot \overrightarrow{OB_i}) = r\cdot \overrightarrow{A_iA_{i+1}}$ ($i = 1, 2, \dots, n$) nên ta có:
$$Q_O(\vec{V}) = \sum_{i=1}^n Q_O(A_iA_{i+1}\cdot \overrightarrow{OB_i}) = r\cdot \sum_{i=1}^n \overrightarrow{A_iA_{i+1}} = \vec{0}.$$
Do đó $\vec{V} = \vec{0}$. Mà theo giả thiết ta có $OB_i = r$ ($i = 1, 2, \dots, n$) nên áp dụng mệnh đề trên ta có:
$$\sum_{i=1}^n A_iA_{i+1}\cdot MB_i \ge r\cdot \sum_{i=1}^n A_iA_{i+1}. \qquad (6)$$

Đặt $\widehat{B_iOB_{i+1}} = 2X_i$ ($i = 1, 2, \dots, n;\; B_{n+1} = B_1$). Dễ dàng thấy rằng $0 < X_i < \dfrac{\pi}{2}$ và $A_iA_{i+1} = r(\tan X_i + \tan X_{i+1})$ *(với $X_{n+1} = X_1$)*. Do vậy từ $(6)$ ta có:
$$\sum_{i=1}^n A_iA_{i+1}\cdot MB_i \ge 2r^2\sum_{i=1}^n \tan X_i \ge 2nr^2\tan\frac{\pi}{n}$$
(theo bất đẳng thức Jensen, do $\sum_{i=1}^n X_i = \pi$).

Dấu "$=$" xảy ra khi và chỉ khi $M \equiv O$ và $X_i = \dfrac{\pi}{n} \Leftrightarrow M$ trùng $O$ và $A_1A_2\dots A_n$ là đa giác đều (đpcm).

### Ví dụ 3
Cho hình chóp tam giác đều $S.ABC$ ngoại tiếp mặt cầu tâm $O$ bán kính $r$. Gọi $S_1, A_1, B_1, C_1$ là điểm tiếp xúc của mặt cầu với mặt đối diện với các đỉnh $S, A, B, C$. Gọi $Q_1, Q_2, Q_3, Q_4$ là diện tích các mặt của hình chóp đối diện với đỉnh $S, A, B, C$. Chứng minh rằng:
$$Q_1\cdot MS_1 + Q_2\cdot MA_1 + Q_3\cdot MB_1 + Q_4\cdot MC_1 \ge 24\sqrt{3}\,r^3.$$

**Giải:** Theo định lí con nhím cho tứ diện ta có:
$$Q_1\cdot \overrightarrow{OS_1} + Q_2\cdot \overrightarrow{OA_1} + Q_3\cdot \overrightarrow{OB_1} + Q_4\cdot \overrightarrow{OC_1} = \vec{0}.$$
Mặt khác ta có $OS_1 = OA_1 = OB_1 = OC_1 = r$, nên theo mệnh đề trên ta có:
$$Q_1\cdot MS_1 + Q_2\cdot MA_1 + Q_3\cdot MB_1 + Q_4\cdot MC_1 \ge (Q_1 + Q_2 + Q_3 + Q_4)r. \qquad (7)$$

Gọi $u$ là góc tạo bởi mặt bên và đáy hình chóp, ta dễ dàng chứng minh được rằng:
$$Q_1 + Q_2 + Q_3 + Q_4 = Q_1\left(1 + \frac{1}{\cos u}\right) \qquad \text{và} \qquad Q_1 = 3\sqrt{3}\,r^2\cot^2\frac{u}{2}$$
*(ghi chú: bản in gốc ghi $Q_1 = 3\sqrt{3}\,r^2\cot(u/2)$ và $Q_1\cdot MS_1 + \dots \ge 3\sqrt{3}\,r^3\cot\frac{u}{2}(1 + \frac{1}{\cos u})$ với $x = \tan\frac{u}{2} \in (0, 1)$, nhưng biểu thức $\cot\frac{u}{2}\left(1 + \frac{1}{\cos u}\right) = \frac{2}{x(1 - x^2)}$; khi xét $Q_1 = 3\sqrt{3}\,r^2\cot^2\frac{u}{2}$ thì kết quả cuối cùng với $u \in (0, 90^\circ)$ vẫn cho bất đẳng thức đúng)*.

Đặt $x = \tan\dfrac{u}{2}$, vì $0 < u < 90^\circ$ nên $0 < x < 1$, ta có:
$$\cot\frac{u}{2}\left(1 + \frac{1}{\cos u}\right) = \frac{2}{x(1 - x^2)} > \frac{2}{x(1 - x)} \ge 8. \qquad (9)$$
Từ $(7)$ và $(9)$ suy ra điều phải chứng minh.

## Bài tập áp dụng

Do khuôn khổ bài báo nên tôi chỉ đưa ra một số ví dụ áp dụng mệnh đề trên là một tính chất của một hệ điểm có tâm tỉ cự cách đều hệ điểm đã cho và hệ số tỉ cự dương. Các bài toán trên nếu sử dụng phương pháp tổng hợp để giải ta sẽ gặp khó khăn không nhỏ. Sau đây là một số bài tập mà lời giải sẽ rất gọn nếu sử dụng mệnh đề 1:

1. **Bài 1:** Cho tam giác nhọn $ABC$ nội tiếp đường tròn tâm $O$ bán kính $R$. Hãy tìm giá trị bé nhất của đại lượng sau:
   $$S = \tan\frac{A}{2}(MB + MC) + \tan\frac{B}{2}(MC + MA) + \tan\frac{C}{2}(MA + MB)$$
   khi điểm $M$ thay đổi trong không gian và tam giác $ABC$ thay đổi sao cho nó luôn nhọn và luôn nội tiếp trong đường tròn tâm $O$ bán kính $R$ cố định. Hãy mở rộng bài toán trên cho trường hợp $n$-giác nội tiếp.
2. **Bài 2:** Cho $x \in \mathbb{R}$, hãy tìm giá trị bé nhất của:
   $$f(x) = \sum_{k=0}^{n-1} \sqrt{x^2 + g^2(x) - 2\left[x\cos\left(a + \frac{2k\pi}{n}\right) + g(x)\sin\left(a + \frac{2k\pi}{n}\right)\right] + 1},$$
   trong đó $g(x)$ là một hàm số mà đồ thị của nó qua gốc tọa độ, $a$ là số thực tùy ý.

Tâm tỉ cự của hệ điểm có ứng dụng khá nhiều trong việc giải các bài toán hình học. Nếu các bạn chịu khó đầu tư suy nghĩ về việc áp dụng này sẽ giúp các bạn thành công khi tìm các lời giải bài toán mà nhiều khi phương pháp tổng hợp tỏ ra ít có hiệu quả. Chúc các bạn thành công!

*Ghi chú $(*)$:* Với bộ $k_1, k_2, \dots, k_n$ thỏa $\displaystyle\sum_{i=1}^n k_i \ne 0$, điểm $O$ tồn tại duy nhất thỏa $(*)$ được gọi là tâm tỉ cự của hệ điểm $A_1, A_2, \dots, A_n$ ứng với hệ số tỉ cự $k_1, k_2, \dots, k_n$.
