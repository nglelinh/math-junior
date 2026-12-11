---
layout: thtt_article
title: "Giải trí toán học: Giải đáp bài «Mừng Xuân Kỷ Mão» — Nửa nạc, nửa mỡ!"
slug: "16-giai-tri-toan-hoc"
section: "Giải trí toán học"
author: "Bình Phương, Nguyễn Đình Tùng"
issue: 260
month: "02"
year: 1999
magazine_pages: "Bìa 3"
pages: "Bìa 3"
lang: vi
permalink: /thtt/260/16-giai-tri-toan-hoc/
---

<figure class="thtt-fig">
  <img src="{{ '/public/thtt/260/photos/banner-giai-tri.webp' | relative_url }}" alt="Chuyên mục Giải trí toán học">
</figure>

## Giải đáp bài «Mừng Xuân Kỷ Mão»

Bài toán yêu cầu thay các chữ $K, Y, M, A, O$ bởi các chữ số phân biệt trong phép nhân ở dưới, trong đó $K \ne 0$ và các chữ số $a, b, c, d, e$ đều khác $0$ (để tích của mỗi số đó với số $\overline{KYMAO}$ không gồm toàn chữ số $0$):

```
         K Y M A O
       × a b c d e
       -----------
       * * * * * O
     * * * * * A
     * * * * M
   * * * * Y
 * * * * K
 -----------------
 * * * * * * * * * *
```

Tích của $e$ với $\overline{KYMAO}$ là số có $6$ chữ số và tận cùng bởi chữ số $O$ nên $e \ne 1$ và $O \cdot (e - 1)$ chia hết cho $10 = 2 \cdot 5$ $(*)$.

Từ $e \ne 1 \Rightarrow O \ne 1$. Mỗi chữ số $a, b, c, d, e$ nhân với chữ số $O$ cho các số có chữ số tận cùng $K, Y, M, A, O$ khác nhau nên $O \ge 2$, đồng thời $a, b, c, d, e$ đôi một khác nhau và đều lớn hơn $1$ $(**)$.

Từ $(*)$, nếu $O = 5$ thì sau khi nhân $O$ với ba số $c, d, e$ ta được ít nhất $2$ chữ số tận cùng trong $3$ chữ số $M, A, O$ là giống nhau, trái giả thiết. Do đó $e - 1 = 5 \Rightarrow e = 6$. Từ đó suy ra $K, Y, M, A, O$ đều là các chữ số chẵn.

Tích của $a \ge 2$ với $\overline{KYMAO}$ là số có $5$ chữ số nên $K < 5 \Rightarrow K = 4$ hoặc $K = 2$. Nếu $K = 4$ thì các số phân biệt $a, b, d$ đều nhỏ hơn $3$ (do tích của mỗi số đó với $\overline{KYMAO}$ có $5$ chữ số) mà $a, b, d$ đều lớn hơn $1$ do $(**) \Rightarrow$ không xảy ra. Vậy $K = 2$.

Trong $5$ chữ số chẵn phân biệt $K, Y, M, A, O$ phải có chữ số $0$ mà $a, b, d$ đều nhỏ hơn $5$ nên chỉ xảy ra $c = 5 \Rightarrow M = 0$.

Nếu $a \le 3$, do $\overline{KYMAO} \le 28100$ (vì $Y \le 8,\; M = 0$) và $\overline{abcde} \le 34540$ (vì $K = 2$ và $b, d \le 4$) nên tích $2$ số đó bằng $970574000$ chỉ có $9$ chữ số, trái giả thiết. Vậy $a = 4 \Rightarrow O = 8$ và $b, d$ chỉ có thể lấy các giá trị $2, 3$.

Nếu $b = 2 \Rightarrow Y = 6 \Rightarrow \overline{KYMAO} \times a = \overline{26MAO} \times 4$ có $6$ chữ số, trái giả thiết. Vậy chỉ xảy ra $b = 3,\; d = 2 \Rightarrow Y = 4,\; A = 6$. Lúc đó $\overline{KYMAO} = 24068$ và $\overline{abcde} = 43526$, thử lại ta thấy thỏa mãn đề bài. Bài toán có nghiệm duy nhất.

Rất nhiều bạn đã gửi bài về Tòa soạn, trong đó có bạn Nguyễn Khánh An gửi từ Singapo cho đáp số đúng, nhưng phần lớn không giải thích cách giải hoặc lập luận không chặt chẽ. Một ít "thợ" đã kiên trì thử lần lượt với các chữ số từ $0$ đến $9$ và viết tới $23$ trang để đến kết quả.

**Năm quà Xuân "lì xì" cho năm bạn:**
1. **Lê Việt Hùng**, 7B, THCS An Lão, Bình Lục, Hà Nam.
2. **Võ Nhật Quý**, 10D, PTTH Krông-pac, Đắc Lắc.
3. **Trần Quang Ninh**, 9A, trường Quốc học Quy Nhơn, Bình Định.
4. **Võ Xuân Minh**, $9^1$, THCS Cam Nghĩa, Cam Ranh, Khánh Hòa.
5. **Nguyễn Lê Việt Minh**, 10B, PTTH chuyên Yên Bái, Yên Bái.

*(Bình Phương)*

---

## Nửa nạc, nửa mỡ!

Dã sử *Thủy Hử Tân Biên* kể rằng bà Hỗ Tam Nương không thích ăn mỡ, còn phu quân Vương Anh thì mỡ không chê mà chê nạc. Họ cùng nhau ăn hết $1$ thùng thịt mỡ trong $60$ ngày mà nếu riêng Tam Nương thì phải ròng rã $30$ tuần mới hết. Thế nhưng thùng toàn nạc chỉ $8$ tuần là được cả hai chén hết veo, còn riêng mình chàng Vương thì phải lặc lè $40$ tuần mới xơi hết.

Có một thùng một nửa là nạc, một nửa là mỡ. Lúc đầu, chàng chọn ăn mỡ, nàng chọn ăn nạc theo ý thích riêng của mình, cho đến khi phải cùng giải quyết thứ mình không thích để hỗ trợ người bạn đời cho đến hết. Hỏi phải bao lâu cả hai mới hoàn thành nhiệm vụ: vét nhẵn thùng này?

*(Nguyễn Đình Tùng — CĐSP Hà Nội)*

<figure class="thtt-fig">
  <img src="{{ '/public/thtt/260/photos/illus-giai-tri-ky-mao.webp' | relative_url }}" alt="Minh họa Giải trí toán học Xuân Kỷ Mão">
  <figcaption>Minh họa chuyên mục Giải trí toán học</figcaption>
</figure>
