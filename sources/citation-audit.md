# Аудит библиографии — завершённая сверка для передачи

Дата: 17.12.2026. Покрытие цитирований проверено по срезу `1f50329` от 18.12.2026; шесть источников, позднее добавленных в main, в эту сверку не включены. Проверена структура исходных 113 записей и метаданные 61 цитируемой работы. Подготовленные списки используют 61 работу для русской версии и три реально цитируемые работы для английских материалов Алексея. Это проверка библиографической идентичности и версий, а не подтверждение каждого научного утверждения чужих разделов по полным текстам.

Статусы: published — 45, technical_report — 1, verified_preprint — 12, web_resource — 3. Для проверенных препринтов отдельная рецензируемая версия не подтверждена поиском на дату проверки; утверждение об отсутствии такой версии не делается. Пустые DOI/пагинация у онлайн-публикаций не заполнялись предположениями. Полные списки авторов, поля и изменения сохранены в `reference-verification.json`.

## Разрешённые расхождения

- Greshake et al.: подтверждена AISec 2023 версия, **79–90**, DOI **10.1145/3605764.3623985**. AgentPoison: NeurIPS 2024, **130185–130213**, DOI **10.52202/079017-4136**. В IEEE больше нет подстановки препринтов вместо этих опубликованных работ.
- PIGuard: опубликованная версия имеет другое название и четырёх авторов; прежний ключ `li2024injecguard` сохранён для совместимости.
- PromptShield: конференционный год **2025**, несмотря на 2024 в одном поле Crossref; подтверждено online-датой и авторской библиографией.
- Zhan et al. Adaptive Attacks: страницы **7116–7132** по официальному ACL Anthology вместо несовпадающей пагинации Crossref.
- Robustness via Referencing: имя **Yabo Li** проверено по опубликованному PDF, а не переставлено по ошибочному HTML/BibTeX полю.
- Pearce et al.: сохранена исходная IEEE S&P 2022 версия; одноимённая журнальная публикация CACM 2025 не смешана с ней.
- Здесь не меняются ключи с годом препринта: год публикации берётся из поля `year`. Чужие русские разделы не переименовывались и не переписывались.

## Поключевой журнал

| Ключ | Выбранная версия | Что изменено относительно исходной базы | Основание / примечание |
|---|---|---|---|
| `yao2022react` | Опубликованная версия, 2023 | year, booktitle | [источник](https://openreview.net/forum?id=WE_vluYUL-X) — ICLR 2023 подтверждён camera-ready сведениями arXiv; OpenReview требует browser challenge. Онлайн-публикация, пагинация и DOI не предполагаются. |
| `wang2023a` | Опубликованная версия, 2024 | title, author, year, volume, number, eid | [источник](https://api.crossref.org/works/10.1007%2Fs11704-024-40231-1) |
| `lewis2020retrieval` | Опубликованная версия, 2020 | booktitle, volume, pages | [источник](https://proceedings.neurips.cc/paper/2020/hash/6b493230205f780e1bc26945df7481e5-Abstract.html) |
| `zverev2024can` | Опубликованная версия, 2025 | author, year, booktitle, pages | [источник](https://proceedings.iclr.cc/paper_files/paper/2025/hash/a77eadda332b6d4a9ae1e0e4024555f2-Abstract-Conference.html) |
| `greshake2023not` | Опубликованная версия, 2023 | title, booktitle, pages, doi | [источник](https://api.crossref.org/works/10.1145%2F3605764.3623985) |
| `owasp2025llm` | Официальный веб-ресурс, 2024 | Нет | [источник](https://genai.owasp.org/resource/owasp-top-10-for-llm-applications-2025/) — Дата публикации официальной страницы — 17.11.2024; 2025 относится к названию редакции. |
| `zhan2024injecagent` | Опубликованная версия, 2024 | booktitle, pages, doi | [источник](https://api.crossref.org/works/10.18653%2Fv1/2024.findings-acl.624); [источник](https://aclanthology.org/2024.findings-acl.624/) |
| `debenedetti2024agentdojo` | Опубликованная версия, 2024 | author, booktitle, pages, doi | [источник](https://api.crossref.org/works/10.52202%2F079017-2636) |
| `yi2023benchmarking` | Опубликованная версия, 2025 | title, year, booktitle, pages | [источник](https://api.crossref.org/works/10.1145%2F3690624.3709179) |
| `zhan2025adaptive` | Опубликованная версия, 2025 | booktitle, pages, doi | [источник](https://api.crossref.org/works/10.18653%2Fv1/2025.findings-naacl.395); [источник](https://aclanthology.org/2025.findings-naacl.395/) — Страницы 7116–7132 по ACL Anthology; значение 7101–7117 в Crossref отклонено как противоречащее первоисточнику. |
| `mudarova2024` | Опубликованная версия, 2024 | volume, number, pages | [источник](https://injoit.org/index.php/j1/article/download/1845/1682); [источник](https://injoit.org/index.php/j1/issue/view/139) |
| `evgrafov2026` | Опубликованная версия, 2026 | volume, number, pages | [источник](https://www.injoit.org/index.php/j1/article/view/2539); [источник](https://www.injoit.org/index.php/j1/issue/view/163) |
| `perez2022ignore` | Опубликованная версия, 2022 | booktitle | [источник](https://arxiv.org/abs/2211.09527) — Workshop указан в author-supplied comments arXiv. Отдельные DOI и сквозные страницы не подтверждены и не добавлены. |
| `liu2023prompt` | Проверенный препринт, 2023 | Нет | [источник](https://arxiv.org/abs/2306.05499) — Проверен препринт; поиск опубликованной версии по названию/идентификатору не подтвердил отдельную публикацию. Это не доказательство её отсутствия. |
| `liu2023formalizing` | Опубликованная версия, 2024 | year, booktitle, pages | [источник](https://www.usenix.org/conference/usenixsecurity24/presentation/liu-yupei) |
| `yi2024jailbreak` | Проверенный препринт, 2024 | Нет | [источник](https://arxiv.org/abs/2407.04295) — Проверен препринт; поиск опубликованной версии по названию/идентификатору не подтвердил отдельную публикацию. Это не доказательство её отсутствия. |
| `shen2023do` | Опубликованная версия, 2024 | year, booktitle, pages, doi | [источник](https://api.crossref.org/works/10.1145%2F3658644.3670388) |
| `zou2023universal` | Проверенный препринт, 2023 | Нет | [источник](https://arxiv.org/abs/2307.15043) — Проверен препринт; поиск опубликованной версии по названию/идентификатору не подтвердил отдельную публикацию. Это не доказательство её отсутствия. |
| `wei2023jailbroken` | Опубликованная версия, 2023 | booktitle, volume, pages, doi | [источник](https://api.crossref.org/works/10.52202%2F075280-3508); [источник](https://proceedings.neurips.cc/paper_files/paper/2023/hash/fd6613131889a4b656206c50a8bd7790-Abstract-Conference.html) |
| `chao2023jailbreaking` | Опубликованная версия, 2025 | year, booktitle, pages, doi | [источник](https://api.crossref.org/works/10.1109%2Fsatml64287.2025.00010) |
| `schulhoff2023ignore` | Опубликованная версия, 2023 | title, author, booktitle, pages, doi | [источник](https://aclanthology.org/2023.emnlp-main.302/) — Название опубликованной версии и имя Anson Kost взяты из ACL Anthology, а не перенесены из препринта. |
| `chen2024agentpoison` | Опубликованная версия, 2024 | booktitle, volume, pages, doi | [источник](https://api.crossref.org/works/10.52202%2F079017-4136); [источник](https://proceedings.neurips.cc/paper_files/paper/2024/hash/eb113910e9c3f6242541c1652e30dfd6-Abstract-Conference.html) |
| `maloyan2026sleeper` | Опубликованная версия, 2026 | author, volume, number, pages | [источник](https://injoit.org/index.php/j1/article/view/2621); [источник](https://www.injoit.org/index.php/j1/issue/view/164) |
| `zhong2023poisoning` | Опубликованная версия, 2023 | booktitle, pages, doi | [источник](https://api.crossref.org/works/10.18653%2Fv1/2023.emnlp-main.849); [источник](https://aclanthology.org/2023.emnlp-main.849/) |
| `zou2024poisonedrag` | Опубликованная версия, 2025 | year, booktitle, pages | [источник](https://www.usenix.org/conference/usenixsecurity25/presentation/zou-poisonedrag) |
| `xue2024badrag` | Проверенный препринт, 2024 | Нет | [источник](https://arxiv.org/abs/2406.00083) — Проверен препринт; поиск опубликованной версии по названию/идентификатору не подтвердил отдельную публикацию. Это не доказательство её отсутствия. |
| `zhang2026practical` | Опубликованная версия, 2026 | Нет | [источник](https://api.crossref.org/works/10.1145%2F3750555.3811900) |
| `zhang2024hijackrag` | Проверенный препринт, 2024 | Нет | [источник](https://arxiv.org/abs/2410.22832) — Проверен препринт; поиск опубликованной версии по названию/идентификатору не подтвердил отдельную публикацию. Это не доказательство её отсутствия. |
| `shafran2025machine` | Опубликованная версия, 2025 | Нет | [источник](https://www.usenix.org/conference/usenixsecurity25/presentation/shafran) |
| `zhang2024human` | Опубликованная версия, 2024 | Нет | [источник](https://api.crossref.org/works/10.1145%2F3663529.3663786) |
| `castagnaro2025hidden` | Опубликованная версия, 2025 | Нет | [источник](https://api.crossref.org/works/10.1145%2F3733799.3762976) |
| `fu2024imprompter` | Проверенный препринт, 2024 | Нет | [источник](https://arxiv.org/abs/2410.14923) — Проверен препринт; поиск опубликованной версии по названию/идентификатору не подтвердил отдельную публикацию. Это не доказательство её отсутствия. |
| `cohen2024here` | Опубликованная версия, 2025 | title, year, booktitle, pages, doi | [источник](https://cris.tau.ac.il/en/publications/here-comes-the-ai-worm-preventing-the-propagation-of-adversarial-/) |
| `hines2024defending` | Опубликованная версия, 2024 | author, booktitle, volume, pages | [источник](https://ceur-ws.org/Vol-3920/paper03.pdf); [источник](https://ceur-ws.org/Vol-3920/) |
| `chen2024struq` | Опубликованная версия, 2025 | year, booktitle, pages | [источник](https://www.usenix.org/conference/usenixsecurity25/presentation/chen-sizhe) |
| `wallace2024the` | Проверенный препринт, 2024 | Нет | [источник](https://arxiv.org/abs/2404.13208) — Проверен препринт; поиск опубликованной версии по названию/идентификатору не подтвердил отдельную публикацию. Это не доказательство её отсутствия. |
| `wu2024isolategpt` | Опубликованная версия, 2025 | year, booktitle, doi | [источник](https://www.ndss-symposium.org/ndss-paper/isolategpt-an-execution-isolation-architecture-for-llm-based-agentic-systems/); [источник](https://www.ndss-symposium.org/wp-content/uploads/2025-1131-paper.pdf) — DOI проверен в выходных данных опубликованного PDF NDSS 2025; страницы в глобальной пагинации сборника не предполагаются. |
| `nasr2025the` | Опубликованная версия, 2026 | title, author, year, booktitle, pages | [источник](https://www.usenix.org/conference/usenixsecurity26/presentation/nasr) |
| `vassilev2025nist` | Официальный отчёт, 2025 | Нет | [источник](https://csrc.nist.gov/pubs/ai/100/2/e2025/final) — Сохранены шесть авторов по NIST; неполный список из одного автора в Crossref не использован. |
| `deng2024ai` | Опубликованная версия, 2025 | year, volume, number, pages, eid | [источник](https://api.crossref.org/works/10.1145%2F3716628) |
| `morgia2023tgdataset` | Опубликованная версия, 2025 | year, booktitle, pages, doi | [источник](https://api.crossref.org/works/10.1145%2F3690624.3709397) |
| `baumgartner2020the` | Опубликованная версия, 2020 | booktitle, journal, volume, pages, doi | [источник](https://api.crossref.org/works/10.1609%2Ficwsm.v14i1.7348) |
| `namiot2025agents` | Опубликованная версия, 2025 | volume, number, pages | [источник](https://injoit.org/index.php/j1/article/view/2256); [источник](https://injoit.ru/index.php/j1/article/download/2256/1964) |
| `cui2024risk` | Проверенный препринт, 2024 | Нет | [источник](https://arxiv.org/abs/2401.05778) — Проверен препринт; поиск опубликованной версии по названию/идентификатору не подтвердил отдельную публикацию. Это не доказательство её отсутствия. |
| `ruan2023identifying` | Опубликованная версия, 2024 | author, year, booktitle, pages | [источник](https://proceedings.iclr.cc/paper_files/paper/2024/hash/7274ed909a312d4d869cc328ad1c5f04-Abstract-Conference.html) |
| `tete2024threat` | Проверенный препринт, 2024 | Нет | [источник](https://arxiv.org/abs/2406.11007) — Проверен препринт; поиск опубликованной версии по названию/идентификатору не подтвердил отдельную публикацию. Это не доказательство её отсутствия. |
| `mitre2026atlas` | Официальный веб-ресурс, 2026 | Нет | [источник](https://github.com/mitre-atlas/atlas-data/releases/tag/v2026.09) — Версия v2026.09 и дата 15.09.2026 подтверждены официальным релизом atlas-data; используется версия, указанная в проекте, а не утверждение о последней версии. |
| `owasp2025agentic` | Официальный веб-ресурс, 2025 | Нет | [источник](https://genai.owasp.org/resource/owasp-top-10-for-agentic-applications-for-2026/) — Дата публикации официальной страницы — 09.12.2025; 2026 относится к названию редакции. |
| `shi2025progent` | Проверенный препринт, 2025 | Нет | [источник](https://arxiv.org/abs/2504.11703); [источник](https://jxhe.info/) — Проверен препринт; поиск опубликованной версии по названию/идентификатору не подтвердил отдельную публикацию. Это не доказательство её отсутствия. Авторская страница также относит работу к arXiv preprints (2025). |
| `chen2025robustness` | Опубликованная версия, 2026 | year, booktitle, pages, doi | [источник](https://api.crossref.org/works/10.18653%2Fv1/2026.findings-acl.61); [источник](https://aclanthology.org/2026.findings-acl.61/); [источник](https://aclanthology.org/2026.findings-acl.61.pdf) — Имя Yabo Li сохранено по первой странице опубликованного PDF; порядок Li Yabo в HTML/BibTeX метаданных не перенесён. |
| `chen2024secalign` | Опубликованная версия, 2025 | year, booktitle, pages | [источник](https://api.crossref.org/works/10.1145%2F3719027.3744836) |
| `inan2023llama` | Проверенный препринт, 2023 | Нет | [источник](https://arxiv.org/abs/2312.06674) — Проверен препринт; поиск опубликованной версии по названию/идентификатору не подтвердил отдельную публикацию. Это не доказательство её отсутствия. |
| `jacob2025promptshield` | Опубликованная версия, 2025 | booktitle, pages, doi | [источник](https://api.crossref.org/works/10.1145%2F3714393.3726501); [источник](https://whothu.github.io/publications/) — Crossref: ошибочная published-print=2024; использован 2025 по published-online, названию CODASPY 25 и библиографии автора. |
| `li2024injecguard` | Опубликованная версия, 2025 | title, author, year, booktitle, pages, doi | [источник](https://aclanthology.org/2025.acl-long.1468/) — Опубликованная версия PIGuard (2025): изменены название и список авторов — добавлены Ning Zhang и Chaowei Xiao; исходный ключ сохранён. |
| `krokhin2025` | Опубликованная версия, 2025 | number, pages, doi | [источник](https://e-notabene.ru/view_article.php?aurora=0&id_article=73939&logged=0&nb=1) |
| `debenedetti2025defeating` | Опубликованная версия, 2026 | year, booktitle, pages, doi | [источник](https://api.crossref.org/works/10.1109%2Fsatml68715.2026.00040) |
| `beurerkellner2025design` | Проверенный препринт, 2025 | Нет | [источник](https://arxiv.org/abs/2506.08837) — Проверен препринт; поиск опубликованной версии по названию/идентификатору не подтвердил отдельную публикацию. Это не доказательство её отсутствия. |
| `costa2025securing` | Опубликованная версия, 2026 | year, booktitle | [источник](https://www.microsoft.com/en-us/research/publication/securing-ai-agents-with-information-flow-control/); [источник](https://boriskoepf.de/research.html) — NeurIPS 2026 подтверждён Microsoft Research и страницей автора. Пагинация и издательский DOI не заявлены источником; не достроены. |
| `pearce2022asleep` | Опубликованная версия, 2022 | title, booktitle, pages, doi | [источник](https://api.crossref.org/works/10.1109%2FSP46214.2022.9833571); [источник](https://api.crossref.org/works/10.1109%2Fsp46214.2022.9833571) — Описана исходная IEEE S&P 2022 версия. Одноимённая журнальная версия CACM (2025, DOI 10.1145/3610721) не смешана с конференционной. |
| `spracklen2024package` | Опубликованная версия, 2025 | year, booktitle, pages | [источник](https://www.usenix.org/conference/usenixsecurity25/presentation/spracklen) |
| `zheng2023judging` | Опубликованная версия, 2023 | author, booktitle, pages, doi | [источник](https://api.crossref.org/works/10.52202%2F075280-2020) |

## Граница готовности

Библиографическая сверка перечисленных работ завершена на указанную дату; список готов к передаче автору сборки. Окончательная IEEE-нумерация всей статьи требует английских разделов остальных участников. Неполные нецитируемые позиции из `team-sources.md` (обрезанные записи, GMTP и другие) не добавлялись автоматически. Университетский стандарт, прямо указанный в проекте, использован; дополнительные не предоставленные требования не предполагаются.

Использованы Citation Management 2.3 и проверка первичных метаданных. Статус `agent_checked_primary_records` в JSON означает выполненную агентом сверку; он не подменяет научное утверждение авторами и не выдаёт фиктивную отметку human-verified.
