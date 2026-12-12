---
layout: thtt_article
title: "Trao đổi về sách giáo khoa Giải tích 12 Nâng cao"
slug: "06-trao-doi-ve-sach-giao-khoa-giai-tich-12-nang-cao"
section: "Diễn đàn dạy học toán"
author: "Nguyễn Huy Đoan (Chủ biên SGK Giải tích 12 Nâng cao)"
issue: 375
month: "09"
year: 2008
magazine_pages: "10–11"
pages: "10–11"
lang: vi
permalink: /thtt/375/06-trao-doi-ve-sach-giao-khoa-giai-tich-12-nang-cao/
---

*Trong những lớp bồi dưỡng giáo viên thực hiện chương trình và SGK đổi mới, tác giả bài viết này đã có dịp trao đổi với giáo viên ở các địa phương trong cả nước về nội dung của SGK Giải tích 12 nâng cao, trong đó có những vấn đề được đông đảo giáo viên quan tâm. Bài viết này nhằm giới thiệu và trao đổi với bạn đọc của Tạp chí THTT một số vấn đề như vậy.*

### Vấn đề 1
Trong SGK Giải tích 12 nâng cao, trang 7 có nêu nhận xét: *Giả sử hàm số $f$ có đạo hàm trên khoảng $I$. Nếu $f'(x) \ge 0$ với mọi $x \in I$ (hoặc $f'(x) \le 0$ với mọi $x \in I$) và $f'(x) = 0$ chỉ tại một số hữu hạn điểm của $I$ thì hàm số $f$ đồng biến (hoặc nghịch biến) trên $I$.* Có thể áp dụng nhận xét đó để giải bài toán sau đây được không?

**Bài toán.** *Chứng minh rằng hàm số $f(x) = x + \sin x$ đồng biến trên $\mathbb{R}$ (chú ý rằng đối với hàm số đang xét ta có $f'(x) = 0$ tại vô số điểm trên $\mathbb{R}$).*

**Trả lời.** Ta có thể áp dụng nhận xét trong SGK để giải bài toán trên như sau:

Ta sẽ chứng minh hàm số $f$ đồng biến trên $\mathbb{R}$ bằng định nghĩa, tức là chứng minh:

$$\forall x_1, x_2 \in \mathbb{R},\; x_1 < x_2 \Rightarrow f(x_1) < f(x_2).$$

Muốn vậy, khi đã cho $x_1$ và $x_2$ ta chọn một khoảng $(a; b)$ nào đó chứa $x_1$ và $x_2$ (hiển nhiên luôn chọn được một khoảng như vậy). Ta có $f'(x) = 1 + \cos x \ge 0$ với mọi $x$. Rõ ràng phương trình $1 + \cos x = 0$ chỉ có hữu hạn nghiệm trên khoảng $(a; b)$. Vậy trên khoảng $(a; b)$ hàm số $f$ thỏa mãn các điều kiện được nêu trong nhận xét nói trên, nên hàm số $f$ đồng biến trên khoảng đó, tức là $f(x_1) < f(x_2)$. Đó là điều cần chứng minh.

### Vấn đề 2
Để tìm tiệm cận xiên của đồ thị hàm số $y = \dfrac{2x^2 - 3x + 1}{2x - 1}$ (khi $x \to +\infty$), một học sinh đã làm như sau:

$$a = \lim_{x \to +\infty} \frac{y}{x} = \lim_{x \to +\infty} \frac{2x^2 - 3x + 1}{x(2x - 1)} = 1;$$

$$b = \lim_{x \to +\infty} (y - ax) = \lim_{x \to +\infty} \left(\frac{2x^2 - 3x + 1}{2x - 1} - x\right) = \lim_{x \to +\infty} \left(\frac{-2x + 1}{2x - 1}\right) = -1.$$

Suy ra đồ thị hàm số có tiệm cận xiên là $y = x - 1$ (khi $x \to +\infty$). Nhưng đường thẳng này (với $x \ne \dfrac{1}{2}$) lại trùng với đồ thị của hàm số đã cho, vì

$$y = \frac{2x^2 - 3x + 1}{2x - 1} = x - 1 \quad \text{với } x \ne \frac{1}{2}.$$

Vậy kết quả trên có đúng không?

**Trả lời.** Từ định nghĩa tiệm cận xiên (SGK Giải tích 12 nâng cao, trang 32), có thể thấy ngay rằng: *Mỗi đường thẳng cũng là tiệm cận xiên của chính nó.* Do đó kết quả mà học sinh tìm được trên đây là hoàn toàn đúng.

Chú ý rằng hàm số đang xét không có tiệm cận đứng vì $\lim\limits_{x \to \frac{1}{2}} y = -\dfrac{1}{2}$.
