---
layout: thtt_article
title: "Du lịch thế giới qua các bài toán hay (Giải bài toán 116 – Đề bài toán 118)"
slug: "du-lich-the-gioi-qua-cac-bai-toan-hay-116-118"
section: "Du lịch thế giới qua các bài toán hay"
author: "Như Hoàng – Khánh Hữu"
issue: 588
month: 6
year: 2026
magazine_pages: "46"
pages: "46"
lang: vi
permalink: /thtt/588/du-lich-the-gioi-qua-cac-bai-toan-hay-116-118/
---

<figure class="thtt-fig">
  <img src="{{ '/public/thtt/588/photos/sec-du-lich.webp' | relative_url }}" alt="Chuyên mục Du lịch thế giới qua các bài toán hay">
</figure>

## Giải bài toán 116 (IMO 1969)

*Cho $$n$$ điểm trong mặt phẳng, với $$n > 4$$, trong số đó không có ba điểm nào thẳng hàng. Chứng minh rằng có ít nhất $$\dfrac{(n - 3)(n - 4)}{2}$$ tứ giác lồi tạo thành có đỉnh nằm trong số $$n$$ điểm đó.*

**Lời giải.** Trước tiên ta xét $$5$$ điểm bất kỳ, không có $$3$$ điểm nào thẳng hàng. Ta vạch một bao lồi từ $$5$$ điểm này. Nếu bao lồi này có hơn $$3$$ điểm thì hiển nhiên có ít nhất một tứ giác lồi. Nếu chỉ có $$3$$ điểm, chẳng hạn là $$A, B, C$$ thì $$2$$ điểm $$D, E$$ còn lại ắt phải nằm trong tam giác $$ABC$$. Khi đó có $$2$$ đỉnh của tam giác $$ABC$$ nằm cùng phía đối với đường thẳng $$DE$$ và cùng với $$D, E$$ tạo thành một tứ giác lồi. Như vậy mệnh đề cần chứng minh đúng với $$n = 5$$ (để ý rằng $$\dfrac{(5 - 3)(5 - 4)}{2} = 1$$).

Xét $$n$$ điểm với $$n > 5$$. Vì không có $$3$$ điểm nào thẳng hàng nên số tất cả các cách chọn $$5$$ điểm trong $$n$$ điểm là:

$$C_n^5 = \frac{n(n - 1)(n - 2)(n - 3)(n - 4)}{120}.$$

Mỗi cách chọn này lại cho ta ít nhất một tứ giác lồi, tuy nhiên bất kỳ tứ giác lồi nào trong số đó cũng có thể được lập từ $$(n - 4)$$ tập hợp khác nhau gồm $$5$$ điểm nói trên, do vậy có ít nhất:

$$\frac{1}{n - 4} C_n^5 = \frac{n(n - 1)(n - 2)(n - 3)}{120}$$

tứ giác lồi được lập từ $$n$$ điểm đã cho.

Để kết thúc chứng minh ta sẽ chứng tỏ rằng:

$$\frac{n(n - 1)(n - 2)(n - 3)}{120} \ge \frac{(n - 3)(n - 4)}{2}, \quad \forall n \ge 5 \quad (1).$$

Thật vậy, bất đẳng thức (1) tương đương với:

$$n(n - 1)(n - 2) \ge 60(n - 4) \Leftrightarrow n(n - 1)(n - 2) - 60(n - 4) \ge 0 \quad (2).$$

Dễ thấy rằng $$n = 5$$ và $$n = 6$$ là các nghiệm của phương trình (2), do đó ta phân tích vế trái thành nhân tử:

$$f(n) = n(n - 1)(n - 2) - 60(n - 4) = (n - 5)(n - 6)(n + 8), \quad \forall n \ge 5.$$

Với $$n = 5$$ hoặc $$n = 6$$ thì $$f(n) = 0$$; với $$n > 6$$ thì $$f(n) > 0$$. Do đó (2) được chứng minh.

**Kết luận:** Vậy có ít nhất $$\dfrac{(n - 3)(n - 4)}{2}$$ tứ giác lồi tạo thành có đỉnh nằm trong số $$n$$ điểm đã cho.

*Nhận xét (Như Hoàng, Hà Nội):* Hoan nghênh bạn Vũ Đức Duy (phường Bình Lợi Trung, TP. Hồ Chí Minh) đã có lời giải đúng cho bài toán này.

## Đề bài toán 118

*Bạn đọc hãy gửi lời giải về Tòa soạn TH&TT trước ngày 30/7/2026.*

**Bài toán 118.** *Cho tam giác $$ABC$$ vuông tại $$C$$, đường cao $$CH$$. Gọi $$M$$ là trung điểm của cạnh huyền $$AB$$ và $$P$$ là một điểm nằm bên trong tam giác $$ABC$$ sao cho $$AP = AC$$. Chứng minh rằng đường thẳng $$PM$$ là tia phân giác của góc $$\widehat{BPH}$$ khi và chỉ khi $$\widehat{A} = \dfrac{\pi}{3}$$.*

*Khánh Hữu (Hà Nội)*
