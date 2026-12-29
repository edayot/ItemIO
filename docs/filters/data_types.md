# Data types

These types are used in the whole documentation.

## Filter

Every field is optional. An item must match all the fields that are present.

```ts
{
    id: string[],
    item_predicate: string,
    ctc: {id?: string, from: string}[],
    smithed: {id: string[]},
    energy: any,
    merge: object,
    minecraft: {[item_tag: string]: 1b} // deprecated, use item_predicate
}
```

[Built-in filters](integrated_filters.md) describes each field. Datapacks can add their own fields with
[custom filters](function_calls.md#itemioeventfilter_v2).

## Filters

A list of filters. An item must match at least one of them. An empty list accepts every item.

```ts
Filter[]
```
