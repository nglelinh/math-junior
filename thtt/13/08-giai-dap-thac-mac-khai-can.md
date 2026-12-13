---
layout: thtt_article
title: "Phép khai căn bậc 2, bậc 3 và bậc n không dùng bảng"
slug: "08-giai-dap-thac-mac-khai-can"
section: "Giải đáp thắc mắc"
author: "Phan Đình Khảo – Lại Đức Thịnh"
issue: 13
month: "10"
year: 1965
magazine_pages: "12–14"
lang: vi
permalink: /thtt/13/08-giai-dap-thac-mac-khai-can/
---

<figure class="thtt-fig">
  <img src="{{ '/public/thtt/13/photos/banner-giai-dap-thac-mac.webp' | relative_url }}" alt="Tiêu đề chuyên mục Giải đáp thắc mắc">
</figure>

**Hỏi:**
1. Để tìm căn bậc 2 của một số ngoài việc dùng bảng, ta có thể dùng phép khai căn để tính, đề nghị giải thích rõ phương pháp làm (về lý luận).
2. Ta có thể tìm được căn bậc 3, bậc 4, ..., bậc $n$ mà không cần dùng đến bảng? Phương pháp làm?

*Phan Văn Mạnh (Cẩm Xuyên — Hà Tĩnh)*

## Đáp

### 1. Cơ sở lý luận của quy tắc khai căn bậc 2

Khi xây dựng quy tắc khai căn bậc 2, ta dựa vào quy tắc nâng lên lũy thừa bậc 2 (tức là phép bình phương), mà chủ yếu thông qua việc sử dụng hằng đẳng thức $(a + b)^2 = a^2 + 2ab + b^2$, để làm cơ sở cho quá trình lý luận của quy tắc thực tiễn lâu nay ta vẫn thường dùng.

Ta có (bằng tính trực tiếp) $\sqrt{2853} = 53{,}41\ldots$ Thực chất của việc tính $\sqrt{2853}$ là chỉ ra quy tắc để tìm các chữ số $5, 3, 4, 1, \ldots$ và hàng nó đứng.

Chúng ta bước vào tìm hiểu quá trình lập luận (để cho đơn giản, đương nhiên cũng không mất tính tổng quát, ta xét phép khai căn bậc hai của một số nguyên).

Nhờ cách phân nhóm (theo 2 chữ số một kể từ phải, riêng nhóm cuối cùng bên trái có thể chỉ gồm 1 chữ số), chúng ta nhanh chóng xác định được chữ số đầu tiên với hàng nó đứng.

Trở lại thí dụ, tìm $\sqrt{2853}$ ta có:

$$2500 < 2853 < 3600$$

($25$ là số lớn nhất trong các số chính phương bé hơn $28$, còn $36$ là số bé nhất trong các số chính phương lớn hơn $28$. Chúng được xác định bằng cách thử trực tiếp). Từ đó:

$$50 < \sqrt{2853} < 60.$$

Từ bất đẳng thức kép này, ta suy ra đẳng thức quan trọng sau:

$$\sqrt{2853} = 50 + h. \tag{1}$$

Ta trình bày song song quy tắc thực tiễn tính $\sqrt{2853}$:

```text
      28.53   | 53,41...
   -  25      |-----------------
  ----------  | 2 × 5 = 10
       3 53   | 103 × 3 = 309       (3)
   -   3 09   |-----------------
  ----------  | 2 × 53 = 106
         4400 | 1064 × 4 = 4256     (4)
   -     4256 |-----------------
  ----------  | 2 × 534 = 1068
          14400 | 10681 × 1 = 10681 (1)
   -      10681 |
  ------------- |
           3719 |
```

Ta đã xác định được chữ số đầu tiên của căn là $5$, và nó đứng ở hàng chục. Ta tiếp tục xác định các chữ số tiếp theo. Từ $(1)$ suy ra:

$$\begin{aligned}
2853 &= (50 + h)^2, \\
353 &= 2 \times 50h + h^2. \tag{2}
\end{aligned}$$

Bằng cách nhẩm, và thử trực tiếp ta có:

$$2 \times 50 \times 3 + 3^2 = 309 < 353 < 2 \times 50 \times 4 + 4^2 = 416. \tag{3}$$

Từ $(2)$ và $(3)$ suy ra:

$$3 < h < 4 \quad \text{hay là} \quad h = 3 + h_1 \quad (0 < h_1 < 1). \tag{4}$$

Từ $(2)$ và $(4)$ suy ra:

$$\begin{aligned}
353 &= 2 \times 50(3 + h_1) + (3 + h_1)^2, \\
353 - (2 \times 50 + 3)\cdot 3 &= 2 \times 53 h_1 + h_1^2, \\
353 - \underline{103 \times 3} &= 2 \times 53 h_1 + h_1^2.
\end{aligned}$$

Tiếp tục quá trình tính toán, càng ngày ta càng xác định được nhiều chữ số của căn thức, nếu đến một lúc nào đó, ta có $h_i = 0$, thì quá trình tính toán dừng lại, và ta được giá trị đúng của căn thức; song điều đó ít khi gặp mà nói chung quá trình tính toán kéo dài vô hạn, lúc bấy giờ ta chỉ được giá trị gần đúng của căn thức mà thôi.

Trong thực tế, ta luôn luôn tiếp xúc với phép tính khai căn các số, nếu áp dụng quá trình lý luận dài dòng, phức tạp trên, thì đến bao giờ mới giải quyết xong một con tính! Hơn nữa với trình độ chung của lớp 6, 7, 8 cũng khó tiếp thu và khó nhớ quá trình lý luận (phải thấy các bước lập luận ở đây đã tinh giản đi nhiều). Bởi vậy, căn cứ vào các bước phân tích trên, người ta đưa ra một quy tắc thực tiễn (trình bày ở bảng tính trên) đơn giản hơn, tiện lợi hơn, giúp ta khắc phục các nhược điểm trên.

### 2. Phép khai căn bậc 3 và bậc $n$

Ta cũng có thể sử dụng hằng đẳng thức $(a + b)^3 = a^3 + 3a^2b + 3ab^2 + b^3$, để thiết lập quy tắc khai căn bậc 3. Dưới đây là quy tắc thực tiễn giúp ta tiến hành khai căn bậc 3 một số nguyên (trường hợp số thập phân, ta sẽ đưa về trường hợp một số nguyên).

Muốn khai căn bậc 3 một số nguyên, ta chia số đó thành những nhóm 3 chữ số một kể từ bên phải, nhóm cuối cùng bên trái có thể chỉ gồm một hoặc hai chữ số (ví dụ tìm căn bậc 3 của $187.327.432$).

Đầu tiên, ta lấy căn bậc 3 của số tạo thành bởi nhóm cuối cùng bên trái ($187$), và như vậy ta được chữ số đầu tiên của căn bậc ba ($5$). Lấy nhóm chữ số đầu tiên trừ đi lũy thừa bậc 3 của chữ số đầu tiên vừa tìm thấy ($187 - 5^3$), ta được số dư riêng phần đầu tiên; để tiếp tục, về bên phải của số dư này ta hạ nhóm 3 chữ số tiếp theo ($62.327$), rồi ngắt riêng hai chữ số bên phải ($27$), và đem phần còn lại chia cho 3 lần bình phương của căn số đã tìm được ($623 : (3 \cdot 5^2) \approx 8$), chắc chắn rằng chữ số thứ hai của căn bé hơn hoặc bằng chữ số đầu tiên của thương ($\le 8$).

Muốn biết đích xác ta phải tiến hành thử bằng cách sau: nhân căn số đã tìm được với 3 (tức $5 \times 3$) và viết chữ số cần thử vào bên phải ($158$), rồi nhân số đó với số cần thử ($158 \times 8$), sau đó đem tích tìm được cộng với 3 lần bình phương «căn đã tìm được» có kèm theo 2 chữ số không ($158 \times 8 + 7500$). Tổng này lại được đem nhân với số cần thử $[(158 \times 8 + 7500) \times 8]$. Nếu tích này nhỏ hơn số được tạo thành bởi số dư riêng phần kèm thêm nhóm chữ số cạnh đó ($62.327$), thì số đem thử chính là chữ số thứ hai của căn bậc 3. Nếu không, ta rút đi 1 đơn vị ở số lần thử ($8 - 1 = 7$) và thử lại như trên cho đến khi nào trừ được. Sau phép trừ, ta được số dư riêng phần thứ hai. Ta lại hạ nhóm chữ số tiếp sau đó xuống, và tiếp tục tìm chữ số thứ 3 của căn, như đã tìm chữ số thứ 2. Quá trình tiếp diễn cho đến khi hết các nhóm chữ số; số dư riêng phần cuối cùng là số dư của căn.

Ta thể hiện quy tắc đó như sau:

```text
      187.327.432   | 572
   -  125           |---------------------------------------
  ----------------  | 5² × 3 = 75,   3 × 5 = 15       (thử 8)
       62.3'27      | 158 × 8 = 1264
   -   60.1 93      | + 7500 + 1264 = 8764
  ----------------  | 8764 × 8 = 70112 > 62327
        2.134.4'32  | Vậy 8 không phải là số thứ hai  (8 - 1 = 7)
   -    1.956.2 48  | 157 × 7 = 1099
  ----------------  | + 7500 + 1099 = 8599
          178.1 84  | 8599 × 7 = 60193 < 62327
                    |---------------------------------------
                    | (57)² × 3 = 9747,  3 × 57 = 171 (thử 2)
                    | 1712 × 2 = 3424
                    | + 974700 + 3424 = 978124
                    | 978124 × 2 = 1.956.248 < 2.134.432
```

**Chú ý:** Khi tính toán, ta thay việc tính $(57)^2 \times 3$ bằng phép tính cộng: $1099 + 8599 + 49$ ($49$ là bình phương của số cần thử $7$). Việc thay này là chung cho cả các quá trình về sau, cũng như cho trong các bài tính khai căn bậc 3 khác, với các số tương ứng thích hợp.

Về lý luận, ta cũng có thể dùng các hằng đẳng thức tương ứng $(a + b)^4, \ldots, (a + b)^n$ để tìm căn bậc 4, ..., bậc $n$ của một số. Song trong thực tế, việc tính toán quá phức tạp cho nên không ai nghĩ đến việc nêu ra một quy tắc thực tiễn cho các phép khai căn bậc $n$, với $n \ge 4$. Một cách tính rất màu nhiệm là chuyển qua phép tính lôgarit (được học ở lớp 8), cố nhiên trong trường hợp này ta lại phải dùng đến bảng tính lôgarit.

*PHAN ĐÌNH KHẢO – LẠI ĐỨC THỊNH*
*(Đại học Sư phạm Hà Nội)*
