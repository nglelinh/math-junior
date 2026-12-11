---
layout: thtt_article
title: "Làm thế nào để học toán một cách thông minh?"
slug: "14-lam-the-nao-de-hoc-toan-mot-cach-thong-minh"
section: "Nói chuyện với các bạn trẻ yêu toán"
author: "Lê Hải Châu (Hà Nội)"
issue: 360
month: "06"
year: 2007
magazine_pages: "28–29"
pages: "28–29"
lang: vi
permalink: /thtt/360/14-lam-the-nao-de-hoc-toan-mot-cach-thong-minh/
---

Trong cuộc trò chuyện cùng các bạn trẻ yêu toán, tác giả Lê Hải Châu gợi mở bốn dấu hiệu của người học toán thông minh: biết quan sát và phát hiện quy luật, luôn đặt câu hỏi «tại sao» và «có cách nào hay hơn không», biết nối kết kiến thức giữa các phân môn, và rèn luyện trí nhớ logic thay vì học vẹt. Dẫn lại tinh thần của nhà toán học lớn A. N. Kolmogorov, tác giả nhấn mạnh rằng năng lực toán học không chỉ nằm ở việc nhớ nhiều công thức mà ở khả năng tư duy linh hoạt, nhìn ra bản chất đơn giản đằng sau những bài toán tưởng chừng rắc rối.

## 1. Tập tư duy nhanh nhạy từ những bài toán đố số học

Một số câu đố nhỏ giúp rèn sự tinh ý và tránh lối mòn suy nghĩ:

- **Bài toán chia cam:** Trong giỏ có $5$ quả cam, làm thế nào chia đều cho $5$ em bé sao cho mỗi em được $1$ quả mà trong giỏ vẫn còn $1$ quả? — *Gợi ý:* Đưa cho em thứ năm cả quả cam còn lại đặt trong giỏ.
- **Bài toán bốn người thân:** Có bốn người $A, B, C, D$ sao cho $A$ là bố của $B$, $C$ là bố của $D$, đồng thời $C$ là cháu gọi $A$ bằng bác (hoặc chú). Hỏi quan hệ gia đình giữa bốn người đó được sắp xếp ra sao?

## 2. Phát hiện quy luật và mở rộng trong Đại số

### Hằng đẳng thức bậc ba và bậc năm

Từ hằng đẳng thức quen thuộc: nếu $x + y + z = 0$ thì

$$x^3 + y^3 + z^3 = 3xyz,$$

ta áp dụng ngay cho ba biểu thức có tổng bằng $0$ là $a = x - y$, $b = y - z$, $c = z - x$ để thu được phân tích đẹp mắt:

$$(x - y)^3 + (y - z)^3 + (z - x)^3 = 3(x - y)(y - z)(z - x).$$

Đặt câu hỏi mở rộng lên bậc năm, người học tự kiểm tra và chứng minh được biểu thức

$$(x - y)^5 + (y - z)^5 + (z - x)^5$$

luôn chia hết cho $5(x - y)(y - z)(z - x)$ (thực chất bằng $5(x - y)(y - z)(z - x)(x^2 + y^2 + z^2 - xy - yz - zx)$).

### Quy luật bộ ba Pitago và tổng các bình phương

Quan sát các bộ ba Pitago sơ cấp $(3, 4, 5)$, $(5, 12, 13)$, $(7, 24, 25)$, ..., ta phát hiện công thức tổng quát với mọi $n \in \mathbb{N}^*$:

$$(2n + 1)^2 + \big[2n(n + 1)\big]^2 = \big[2n(n + 1) + 1\big]^2.$$

Tương tự, bằng cách thử với các giá trị nhỏ rồi chứng minh bằng quy nạp, ta ghi nhớ tự nhiên hai công thức tổng bình phương:

$$1^2 + 3^2 + 5^2 + \dots + (2n - 1)^2 = \frac{(2n - 1)(2n)(2n + 1)}{6},$$

$$1^2 + 2^2 + 3^2 + \dots + k^2 = \frac{k(k + 1)(2k + 1)}{6}.$$

### Nối kết kiến thức: Giải một hệ phương trình thi Quốc gia bằng hai con đường

Xét hệ phương trình (Đề thi chọn học sinh giỏi Quốc gia Việt Nam năm 1996):

$$\begin{cases}
\sqrt{3x}\left(1 + \dfrac{1}{x + y}\right) = 2, \\
\sqrt{7y}\left(1 - \dfrac{1}{x + y}\right) = 4\sqrt{2}.
\end{cases}$$

Điều kiện $x > 0$, $y > 0$.

- **Cách 1 (Biến đổi đại số):** Chia hai phương trình lần lượt cho $\sqrt{3x}$ và $\sqrt{7y}$, rồi cộng và trừ hai đẳng thức thu được:

$$1 + \frac{1}{x + y} = \frac{2}{\sqrt{3x}}, \qquad 1 - \frac{1}{x + y} = \frac{4\sqrt{2}}{\sqrt{7y}}.$$

Từ đó rút ra:

$$1 = \frac{1}{\sqrt{3x}} + \frac{2\sqrt{2}}{\sqrt{7y}}, \qquad \frac{1}{x + y} = \frac{1}{\sqrt{3x}} - \frac{2\sqrt{2}}{\sqrt{7y}}.$$

Nhân vế với vế hai đẳng thức trên:

$$\frac{1}{x + y} = \frac{1}{3x} - \frac{8}{7y}.$$

Quy đồng theo tỉ số $t = \dfrac{y}{x} > 0$, ta thu được phương trình bậc hai cho $t$ và giải ra nghiệm duy nhất:

$$x = \frac{11 + 4\sqrt{7}}{21}, \qquad y = \frac{22 + 8\sqrt{7}}{7}.$$

- **Cách 2 (Liên hệ sang số phức):** Đặt $u = \sqrt{x} > 0$, $v = \sqrt{y} > 0$ và xét số phức $z = u + iv$. Khi đó $\dfrac{1}{z} = \dfrac{u - iv}{u^2 + v^2} = \dfrac{u - iv}{x + y}$. Hệ đã cho viết gọn thành một phương trình duy nhất trên tập số phức:

$$z + \frac{1}{z} = \frac{2}{\sqrt{3}} + i\frac{4\sqrt{2}}{\sqrt{7}}.$$

Giải phương trình bậc hai $z^2 - \left(\dfrac{2}{\sqrt{3}} + i\dfrac{4\sqrt{2}}{\sqrt{7}}\right)z + 1 = 0$ rồi tách phần thực, phần ảo dương $u, v > 0$ cũng dẫn tới đúng cặp nghiệm $(x, y)$ ở trên.

## 3. Tự đặt câu hỏi trong Hình học và cách ghi nhớ thông minh

Khi học Hình học, hãy thường xuyên tự đặt những câu hỏi so sánh và tổng quát hóa:
- Trong một hình thoi và một hình vuông có cùng chu vi, hình nào có diện tích lớn hơn?
- Tứ giác tạo bởi trung điểm bốn cạnh của một tứ giác bất kì (hoặc hình thang cân, hình chữ nhật, hình thoi) là hình gì?
- Có đa giác lồi nào mà tổng các góc trong bằng tổng các góc ngoài không? *(Đáp án: tứ giác, vì cả hai tổng đều bằng $360^\circ$.)*

Cuối cùng, để **ghi nhớ toán học một cách thông minh**, người học nên bám ba nguyên tắc: hiểu thấu nguồn gốc công thức trước khi nhớ, gắn kết kiến thức mới với những điều đã biết thành hệ thống, và tận dụng trí nhớ hình ảnh (sơ đồ, hình vẽ, biểu đồ) để nhớ lâu và vận dụng linh hoạt.
