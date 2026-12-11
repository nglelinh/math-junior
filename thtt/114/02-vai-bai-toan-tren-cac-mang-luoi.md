---
layout: thtt_article
title: "Vài bài toán trên các mạng lưới"
slug: "02-vai-bai-toan-tren-cac-mang-luoi"
section: "Tìm hiểu sâu thêm toán học phổ thông"
author: "Phan Đức Thành"
issue: 114
month: "5–6"
year: 1980
magazine_pages: "4–6"
lang: vi
permalink: /thtt/114/02-vai-bai-toan-tren-cac-mang-luoi/
---

Bài này giới thiệu một vài bài toán trên các mạng lưới và một số vấn đề có liên quan đến bài toán đó.

## §1. Các mạng lưới trên mặt phẳng

Cho $O$ là một điểm nào đó, $\vec{a}$ và $\vec{b}$ là các vectơ (không bằng vectơ không và không đồng thẳng). Tập hợp $M$ tất cả những điểm $P$ sao cho

$$
\overrightarrow{OP} = m\vec{a} + n\vec{b},
$$

(trong đó $m, n$ là các số nguyên) được gọi là một *mạng lưới trên mặt phẳng*. Các điểm của $M$ được gọi là các *điểm nút* của mạng lưới đó. Một hình bình hành có đỉnh ở các điểm nút và có các cạnh là các vectơ $\vec{a}$ và $\vec{b}$ được gọi là *hình bình hành cơ sở* hay *hình bình hành sinh ra* mạng lưới đó.

Nếu $\vec{a} \perp \vec{b}$ và $|\vec{a}| = |\vec{b}| = 1$ thì mạng lưới được gọi là *mạng kẻ ô vuông*.

Mạng lưới trên mặt phẳng có các tính chất đơn giản sau đây:

1. Mọi phép dời song song biến một nút nào đó thành một nút khác sẽ biến mạng lưới thành chính nó.
2. *(Bổ đề về đỉnh thứ 4 của hình bình hành).* Nếu $3$ đỉnh của một hình bình hành là các nút của một mạng lưới nào đó thì đỉnh thứ $4$ cũng là nút của mạng lưới đó.
3. Nếu qua hai nút bất kỳ của mạng ta kẻ một đường thẳng thì đường thẳng đó đi qua vô hạn nút. Tất cả các nút nằm trên đường thẳng này cách đều nhau.

Bài toán vui sau đây phản ánh một tính chất quan trọng của mạng lưới.

> Một người đi săn đứng ở nút $A$. Các con thỏ đang ăn ở các nút còn lại của mạng. Người đi săn bắn hú họa (quỹ đạo của viên đạn là một tia xuất phát từ $A$). Người đi săn có bắn trúng chú thỏ nào không?

Tính chất sau đây trả lời câu hỏi trên.

4. *(Bổ đề về người đi săn và con thỏ).* Giả sử tia $X$ đi qua nút $A$ của một mạng lưới nào đó. Khi đó tìm được một nút của mạng lưới sao cho khoảng cách từ nút đó đến tia $X$ sẽ bé hơn một số $\varepsilon > 0$ cho trước.

Vì các tính chất trên đơn giản nên bạn đọc có thể tự chứng minh lấy.

Hơn nữa có thể chứng minh được rằng trong các khoảng cách của từng cặp có thể có giữa các nút của mọi mạng lưới tồn tại một khoảng cách bé nhất.

Tính chất này cùng với tính chất 2 ở trên có thể lấy làm định nghĩa của mạng.

## §2. Các đa giác trên mạng lưới

Ta hãy xét bài toán quan trọng sau đây: Trên mạng lưới kẻ ô vuông có thể vẽ được hay không một đa giác dạng cho trước có các đỉnh đặt tại các nút của lưới? Phần lớn các đa giác không thể vẽ được theo điều kiện đó. Chẳng hạn trong các đa giác đều chỉ có hình vuông là có thể vẽ được như vậy mà thôi.

Một câu hỏi được đặt ra là những đa giác nào thì điều đó có thể làm được một cách gần đúng, tức là có thể đặt các đỉnh của đa giác gần với các nút của mạng lưới một cách tùy ý. Như sẽ thấy ở sau này, điều đó có thể làm được đối với mọi đa giác.

Để làm sáng tỏ những vấn đề trên, ta đưa vào các định nghĩa sau:

**Định nghĩa 1.** Ta nói rằng một đa giác *nội tiếp được* vào một mạng lưới $M$ nếu tồn tại một đa giác đồng dạng với đa giác đã cho có đỉnh đặt tại các nút của mạng lưới.

- **Thí dụ 1.** Hình vuông nội tiếp được vào mạng lưới kẻ ô vuông.
- **Thí dụ 2.** Tam giác đều và lục giác đều nội tiếp được vào mạng lưới có tính chất $|\vec{a}| = |\vec{b}| = 1$, góc $(\vec{a}, \vec{b}) = 60^\circ$.

Song, dễ dàng chứng minh được rằng:

- **Thí dụ 3.** Tam giác đều không nội tiếp được vào mạng lưới ô vuông.
- **Thí dụ 4.** Hình vuông không nội tiếp được vào mạng lưới của thí dụ 2.
- **Thí dụ 5.** Ngũ giác đều không nội tiếp được vào một mạng lưới nào.

*Thực vậy,* giả sử có một mạng lưới để ngũ giác đều nội tiếp. Ta nối tất cả các đường chéo. Theo bổ đề về đỉnh thứ 4 của hình bình hành, các giao điểm của ngũ giác đều cũng là các nút của mạng. Các giao điểm này cũng lập thành một ngũ giác đều. Tiếp tục quá trình này ta thu được các ngũ giác đều bé dần, có cạnh bé hơn khoảng cách tối thiểu giữa các nút của mạng. Đó là điều không thể được.

Một cách tổng quát có thể chứng minh được rằng:

- **Thí dụ 6.** Mọi đa giác đều $n$ cạnh ($n \ge 7$) không nội tiếp được vào một mạng lưới nào.

Phương pháp chứng minh là: giả thiết rằng tồn tại đa giác đều $n$ cạnh có đỉnh tại các điểm nút của mạng và xây dựng đa giác $n$ cạnh bé hơn có đỉnh tại các nút. Tiếp tục quá trình đó, cuối cùng ta đi đến một đa giác đều $n$ cạnh có cạnh bé hơn khoảng cách tối thiểu giữa các nút của mạng. Đó là điều không thể được.

Như vậy bài toán về các đa giác đều nội tiếp vào các mạng lưới đã được giải quyết. Cụ thể là: *Ngoài tam giác, hình vuông và lục giác thì không có đa giác đều nào nội tiếp được vào một mạng lưới nào đó.*

Hơn nữa một đa giác cho trước có dạng tùy ý cũng không thể nội tiếp được vào một mạng lưới nào.

Như vậy trong phần lớn các trường hợp, bài toán nội tiếp một đa giác vào mạng lưới đã đưa đến kết quả phủ định. Vì vậy để bài toán không đi vào ngõ cụt, lẽ tự nhiên ta đưa một yêu cầu yếu hơn, với yêu cầu này đòi hỏi các đỉnh của đa giác rơi vào nút một cách gần đúng. Từ đó ta đưa vào:

**Định nghĩa 2.** Đa giác được gọi là *$\varepsilon$-nội tiếp được* vào một mạng lưới nếu tồn tại đa giác đồng dạng với nó (có hệ số vị tự tự nhiên) sao cho mỗi đỉnh của nó đặt cách một trong những nút của mạng lưới một khoảng bé hơn $\varepsilon$.

Rõ ràng là với $\varepsilon = 0$ ta nhận được định nghĩa về sự nội tiếp được (định nghĩa 1). Tuy nhiên với $\varepsilon$ khá lớn (lớn hơn khoảng cách giữa các nút) định nghĩa đã cho không có nội dung thiết thực. Với hệ số vị tự tự nhiên và với $\varepsilon$ đủ bé bất kỳ, $2$ đỉnh của đa giác không thể rơi vào $\varepsilon$-lân cận của cùng một nút ($\varepsilon$-lân cận của điểm $O$ là hình tròn tâm $O$ bán kính $\varepsilon$). Hơn nữa ta đưa vào:

**Định nghĩa 3.** Ta nói rằng một đa giác *hầu như nội tiếp được* vào một mạng lưới nếu nó $\varepsilon$-nội tiếp được vào mạng lưới đó với mọi $\varepsilon > 0$.

Rõ ràng là nếu một đa giác nội tiếp được (một cách chính xác) thì nó hầu như nội tiếp được. Tuy nhiên mệnh đề ngược lại không đúng.

**ĐỊNH LÝ.** *Tam giác đều hầu như nội tiếp được vào mạng lưới kẻ ô vuông.*

*Chứng minh.* Ta hãy đặt tam giác đều có cạnh bằng $2$ trên lưới kẻ ô vuông như hình vẽ.

<figure class="thtt-fig">
  <img src="{{ '/public/thtt/114/figures/fig-02-h1.svg' | relative_url }}" alt="Tam giác đều A1B1C1 cạnh 2 đặt trên hệ trục tọa độ của lưới kẻ ô vuông">
  <figcaption>Tam giác đều $A_1B_1C_1$ đặt trên lưới kẻ ô vuông</figcaption>
</figure>

Nhờ phép vị tự tâm $O$ và hệ số $k$ tự nhiên, tam giác $A_1B_1C_1$ biến thành tam giác $A_kB_kC_k$, trong đó $A_k$ và $B_k$ là các nút của mạng, còn $C_k$ có tọa độ $(0, k\sqrt{3})$. Vì $A_k$ và $B_k$ là các nút của mạng với mọi $k$ nên bài toán đưa về việc tìm $k$ sao cho khoảng cách từ $C_k$ đến nút gần nhất của mạng bé hơn $\varepsilon$, tức là sao cho $k\sqrt{3}$ sai kém một số nguyên nào đó một số bé hơn $\varepsilon$. Ta lấy số tự nhiên $N$ sao cho $1/N < \varepsilon$ (tức $N > 1/\varepsilon$) và chia khoảng $(0, 1)$ thành $N$ khoảng có độ dài bé hơn $\varepsilon$. Trên đoạn $[0, 1]$ ta để ý đến các điểm $\{k\sqrt{3}\}$, $k = 1, 2, \dots, N + 1$ trong đó $\{x\}$ là phần lẻ của $x$. Rõ ràng là có hai điểm nào đó rơi vào cùng một khoảng con. Chẳng hạn đó là các điểm $\{m\sqrt{3}\}$ và $\{n\sqrt{3}\}$ ($m, n$ là các số tự nhiên, $m > n$), khi đó $(m - n)\sqrt{3}$ khác số nguyên một số bé hơn $1/N$ do đó bé hơn $\varepsilon$. Bằng cách chọn $k = m - n$ ta có điều phải chứng minh.

Hơn nữa xảy ra định lý tổng quát hơn nhiều:

**ĐỊNH LÝ.** *Mọi đa giác hầu như nội tiếp được vào mọi mạng lưới.*

## §3. Hữu tỉ hay vô tỉ

Liên quan đến bài toán nội tiếp đa giác đều trên mạng lưới, trong mục này chúng ta sẽ chứng minh rằng:

- Với những $\alpha \ne k\pi/2,\; (3k \pm 1)\pi/3$ thì $\cos\alpha$ (trong đó $\alpha = p\pi/q$) là số vô tỉ.
- Với những $\alpha \ne k\pi/2,\; (6k \pm 1)\pi/6$ thì $\sin\alpha$ ($\alpha = p\pi/q$) là số vô tỉ.
- Với những $\alpha \ne k\pi,\; \pm\pi/4 + k\pi$ thì $\operatorname{tg}\alpha$ ($\alpha = p\pi/q$) là số vô tỉ.

Để chứng minh mệnh đề trên ta cần đến các tính chất đơn giản sau đây:

1. Với mọi số tự nhiên $n$, hàm $\cos nx$ là đa thức bậc $n$ của $\cos x$ với hệ số nguyên:

$$
\cos nx = P_n(\cos x)
$$

trong đó $P_n(y)$ là đa thức bậc $n$ với hệ số nguyên.

2. Với số tự nhiên $n$:

$$
\sin nx = \sin x \cdot Q_{n-1}(\cos x)
$$

trong đó $Q_{n-1}(y)$ là đa thức bậc $n - 1$ với hệ số nguyên.

Cả hai tính chất đó được chứng minh bằng quy nạp theo $n$. Từ các tính chất 1 và 2 ta suy ra hai hệ quả đơn giản:

3. Nếu $\cos x$ là số hữu tỉ thì $\cos nx$ cũng hữu tỉ, còn các số $\sin x$ và $\sin nx$ thông ước (với $\sin nx \ne 0$).
4. Nếu $(p, q) = 1$ và $\cos(p\pi/q)$ hữu tỉ thì $\cos(\pi/q)$ cũng hữu tỉ.

Để chứng minh tính chất 4 trước hết ta chú ý rằng do $(p, q) = 1$ nên tồn tại số tự nhiên $k$ để $kp = lq + 1$. Do đó nếu số $\cos(p\pi/q)$ hữu tỉ thì số sau cũng hữu tỉ:

$$
\cos(kp\pi/q) = \cos[(lq + 1)\pi/q] = (-1)^l \cos(\pi/q).
$$

Ngược lại nếu số $\cos(\pi/q)$ hữu tỉ thì số $\cos(p\pi/q)$ hữu tỉ với mọi $p$ nguyên.

Vậy với $(p, q) = 1,\; q > 1$, số $\cos(p\pi/q)$ hữu tỉ khi và chỉ khi $\cos(\pi/q)$ hữu tỉ.

Bây giờ ta chứng minh rằng $\cos(\pi/q)$ vô tỉ với mọi số tự nhiên $q > 4$.

Thực vậy, giả sử $\cos(\pi/q) = m_1/n_1$ hữu tỉ. Ta xét đa giác đều có các đỉnh $A_0, A_1, \dots, A_{2q-1}$ nằm trên đường tròn đơn vị và có các góc tương ứng là $0,\; \pi/q,\; \dots,\; (2q - 1)\pi/q$.

Tọa độ của điểm $A_k$ là:

$$
A_k = \left(\cos\frac{k}{q}\pi,\; \sin\frac{k}{q}\pi\right).
$$

Vì $\cos(\pi/q)$ hữu tỉ nên hoành độ của $A_k$ cũng hữu tỉ:

$$
\cos(k\pi/q) = P_k\!\left(\cos\frac{\pi}{q}\right) = m_k/n_k.
$$

Tung độ của $A_k$ bằng tích của số $\sin(\pi/q)$ với số hữu tỉ $Q_{k-1}\!\left(\cos\dfrac{\pi}{q}\right) = r_k/s_k$. Vậy

$$
A_k = \left(\frac{m_k}{n_k},\; \frac{r_k}{s_k}\sin\frac{\pi}{q}\right).
$$

Gọi $D$ là mẫu số chung của các phân số $m_k/n_k,\; r_k/s_k$, khi đó

$$
A_k = \left(\frac{M_k}{D},\; \frac{N_k}{D}\sin\frac{\pi}{q}\right) \qquad (M_k, N_k \text{ nguyên},\; k = 1, 2, \dots, 2q - 1).
$$

Ta xét mạng lưới chữ nhật sinh ra bởi các vectơ $\vec{a}$ và $\vec{b}$ với

$$
|\vec{a}| = 1/D, \qquad |\vec{b}| = \sin(\pi/q)/D.
$$

Rõ ràng các đỉnh của đa giác đều $A_0 A_1 \dots A_{2q-1}$ là các điểm nút của mạng lưới trên. Nhưng điều này không thể có được vì $2q > 8$ hay $q > 4$. Vậy giả thiết $\cos(\pi/q)$ hữu tỉ với $q > 4$ là không đúng. Vậy tất cả các số $\cos(p\pi/q)$ ($q > 4$, $(p, q) = 1$) là số vô tỉ.

Phần còn lại của mệnh đề trên được chứng minh tương tự.
